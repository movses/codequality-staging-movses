void remove_node(node_t **head, const char *data)
{
  node_t *current = *head;
  node_t *prev = NULL;

  while (current)
  {
    if (strcmp(current->data, data) == 0)
    {
      free(current->data);
      free(current);

      if (prev)
      {
        // ruleid: AIK_c_sec_use-after-free
        prev->next = current->next;
      }
      else
      {
        // ruleid: AIK_c_sec_use-after-free
        *head = current->next;
      }
      return;
    }
    prev = current;
    current = current->next;
  }
}

void threshold(const Mat mIm, const DetectorParameters &parameters, Mat &mThresh)
{
  int w = mIm.cols, h = mIm.rows;
  int s = (unsigned)mIm.step;
  CV_Assert(w < 32768);
  CV_Assert(h < 32768);

  CV_Assert(mThresh.step == (unsigned)s);

  // The idea is to find the maximum and minimum values in a
  // window around each pixel. If it's a contrast-free region
  // (max-min is small), don't try to binarize. Otherwise,
  // threshold according to (max+min)/2.
  //
  // Mark low-contrast regions with value 127 so that we can skip
  // future work on these areas too.

  // however, computing max/min around every pixel is needlessly
  // expensive. We compute max/min for tiles. To avoid artifacts
  // that arise when high-contrast features appear near a tile
  // edge (and thus moving from one tile to another results in a
  // large change in max/min value), the max/min values used for
  // any pixel are computed from all 3x3 surrounding tiles. Thus,
  // the max/min sampling area for nearby pixels overlap by at least
  // one tile.
  //
  // The important thing is that the windows be large enough to
  // capture edge transitions; the tag does not need to fit into
  // a tile.

  // XXX Tunable. Generally, small tile sizes--- so long as they're
  // large enough to span a single tag edge--- seem to be a winner.
  const int tilesz = 4;

  // the last (possibly partial) tiles along each row and column will
  // just use the min/max value from the last full tile.
  int tw = w / tilesz;
  int th = h / tilesz;

  uint8_t *im_max = (uint8_t *)calloc(tw * th, sizeof(uint8_t));
  uint8_t *im_min = (uint8_t *)calloc(tw * th, sizeof(uint8_t));

  // first, collect min/max statistics for each tile
  for (int ty = 0; ty < th; ty++)
  {
    for (int tx = 0; tx < tw; tx++)
    {
      uint8_t max = 0, min = 255;

      for (int dy = 0; dy < tilesz; dy++)
      {

        for (int dx = 0; dx < tilesz; dx++)
        {

          uint8_t v = mIm.data[(ty * tilesz + dy) * s + tx * tilesz + dx];
          if (v < min)
            min = v;
          if (v > max)
            max = v;
        }
      }
      im_max[ty * tw + tx] = max;
      im_min[ty * tw + tx] = min;
    }
  }

  // second, apply 3x3 max/min convolution to "blur" these values
  // over larger areas. This reduces artifacts due to abrupt changes
  // in the threshold value.
  uint8_t *im_max_tmp = (uint8_t *)calloc(tw * th, sizeof(uint8_t));
  uint8_t *im_min_tmp = (uint8_t *)calloc(tw * th, sizeof(uint8_t));

  for (int ty = 0; ty < th; ty++)
  {
    for (int tx = 0; tx < tw; tx++)
    {
      uint8_t max = 0, min = 255;

      for (int dy = -1; dy <= 1; dy++)
      {
        if (ty + dy < 0 || ty + dy >= th)
          continue;
        for (int dx = -1; dx <= 1; dx++)
        {
          if (tx + dx < 0 || tx + dx >= tw)
            continue;

          uint8_t m = im_max[(ty + dy) * tw + tx + dx];
          if (m > max)
            max = m;
          m = im_min[(ty + dy) * tw + tx + dx];
          if (m < min)
            min = m;
        }
      }

      im_max_tmp[ty * tw + tx] = max;
      im_min_tmp[ty * tw + tx] = min;
    }
  }
  free(im_max);
  free(im_min);
  im_max = im_max_tmp;
  im_min = im_min_tmp;

  for (int ty = 0; ty < th; ty++)
  {
    for (int tx = 0; tx < tw; tx++)
    {
      // ok: AIK_c_sec_use-after-free
      int min_ = im_min[ty * tw + tx];
      // ok: AIK_c_sec_use-after-free
      int max_ = im_max[ty * tw + tx];

      // low contrast region? (no edges)
      if (max_ - min_ < parameters.aprilTagMinWhiteBlackDiff)
      {
        for (int dy = 0; dy < tilesz; dy++)
        {
          int y = ty * tilesz + dy;

          for (int dx = 0; dx < tilesz; dx++)
          {
            int x = tx * tilesz + dx;

            // threshim->buf[y*s+x] = 127;
            mThresh.data[y * s + x] = 127;
          }
        }
        continue;
      }

      // otherwise, actually threshold this tile.

      // argument for biasing towards dark; specular highlights
      // can be substantially brighter than white tag parts
      uint8_t thresh = saturate_cast<uint8_t>((max_ + min_) / 2);

      for (int dy = 0; dy < tilesz; dy++)
      {
        int y = ty * tilesz + dy;

        for (int dx = 0; dx < tilesz; dx++)
        {
          int x = tx * tilesz + dx;

          uint8_t v = mIm.data[y * s + x];
          mThresh.data[y * s + x] = (v > thresh) ? 255 : 0;
        }
      }
    }
  }

  // we skipped over the non-full-sized tiles above. Fix those now.
  for (int y = 0; y < h; y++)
  {

    // what is the first x coordinate we need to process in this row?

    int x0;

    if (y >= th * tilesz)
    {
      x0 = 0; // we're at the bottom; do the whole row.
    }
    else
    {
      x0 = tw * tilesz; // we only need to do the right most part.
    }

    // compute tile coordinates and clamp.
    int ty = y / tilesz;
    if (ty >= th)
      ty = th - 1;

    for (int x = x0; x < w; x++)
    {
      int tx = x / tilesz;
      if (tx >= tw)
        tx = tw - 1;

      int max = im_max[ty * tw + tx];
      int min = im_min[ty * tw + tx];
      int thresh = min + (max - min) / 2;

      uint8_t v = mIm.data[y * s + x];
      if (v > thresh)
      {
        mThresh.data[y * s + x] = 255;
      }
      else
      {
        mThresh.data[y * s + x] = 0;
      }
    }
  }
  free(im_min);
  free(im_max);

  // this is a dilate/erode deglitching scheme that does not improve
  // anything as far as I can tell.
  if (parameters.aprilTagDeglitch)
  {
    Mat tmp(h, w, mIm.type());
    for (int y = 1; y + 1 < h; y++)
    {
      for (int x = 1; x + 1 < w; x++)
      {
        uint8_t max = 0;
        for (int dy = -1; dy <= 1; dy++)
        {
          for (int dx = -1; dx <= 1; dx++)
          {
            uint8_t v = mThresh.data[(y + dy) * s + x + dx];
            if (v > max)
              max = v;
          }
        }
        tmp.data[y * s + x] = max;
      }
    }

    for (int y = 1; y + 1 < h; y++)
    {
      for (int x = 1; x + 1 < w; x++)
      {
        uint8_t min = 255;
        for (int dy = -1; dy <= 1; dy++)
        {
          for (int dx = -1; dx <= 1; dx++)
          {
            uint8_t v = tmp.data[(y + dy) * s + x + dx];
            if (v < min)
              min = v;
          }
        }
        mThresh.data[y * s + x] = min;
      }
    }
  }
}
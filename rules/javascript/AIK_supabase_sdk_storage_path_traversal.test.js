// controllers/avatarController.js
import { supabase } from '../supabaseClient.js';
import fs from 'fs';

const BUCKET = 'avatars';

// upload
export const uploadAvatar = async (req, res) => {
  try {
    const { companyId } = req.body;
    const file = req.file;
    if (!file || !companyId) return res.status(400).json({ error: 'Missing companyId or file' });

    const filePath = `private/${companyId}/${file.originalname}`;
    const { data, error } = await supabase.storage
      .from(BUCKET)
      // ruleid: AIK_supabase_sdk_storage_path_traversal
      .upload(filePath, fs.createReadStream(file.path), {
        cacheControl: '3600',
        upsert: false,
        contentType: file.mimetype
      });

    fs.unlinkSync(file.path);
    if (error) return res.status(500).json({ error: error.message });
    return res.status(200).json({ message: 'Uploaded', data });
  } catch (err) {
    console.error('Upload failed:', err);
    return res.status(500).json({ error: 'Internal Server Error' });
  }
};

// download
export const downloadAvatar = async (req, res) => {
  try {
    const { companyId, path } = req.body;
    if (!companyId || !path) return res.status(400).json({ error: 'Missing companyId or path' });

    const filePath = `private/${companyId}/${path}`;
    // ruleid: AIK_supabase_sdk_storage_path_traversal
    const { data, error } = await supabase.storage.from(BUCKET).download(filePath);
    if (error) return res.status(500).json({ error: error.message });

    const buf = Buffer.from(await data.arrayBuffer());
    res.setHeader('Content-Type', data.type || 'application/octet-stream');
    res.setHeader('Content-Length', buf.length);
    res.send(buf);
  } catch (err) {
    console.error('Download failed:', err);
    res.status(500).json({ error: 'Internal Server Error' });
  }
};

// createSignedUploadUrl
export const createSignedUploadUrl = async (req, res) => {
  try {
    const { companyId, path, upsert = false, contentType = 'application/octet-stream' } = req.body;
    if (!companyId || !path) return res.status(400).json({ error: 'Missing companyId or path' });

    const filePath = `private/${companyId}/${path}`;
    const { data, error } = await supabase.storage
    .from(BUCKET)
      // ruleid: AIK_supabase_sdk_storage_path_traversal
      .createSignedUploadUrl(filePath, { upsert, contentType });
    if (error) return res.status(500).json({ error: error.message });
    res.status(200).json({ message: 'Signed upload URL created', data });
  } catch (err) {
    console.error('createSignedUploadUrl failed:', err);
    res.status(500).json({ error: 'Internal Server Error' });
  }
};

// uploadToSignedUrl
export const uploadToSignedUrl = async (req, res) => {
  try {
    const { path, token } = req.body;
    const file = req.file;
    if (!path || !token || !file) return res.status(400).json({ error: 'Missing path, token, or file' });

    const { data, error } = await supabase.storage
      .from(BUCKET)
      // ruleid: AIK_supabase_sdk_storage_path_traversal
      .uploadToSignedUrl(path, token, fs.createReadStream(file.path), {
        contentType: file.mimetype
      });

    fs.unlinkSync(file.path);
    if (error) return res.status(500).json({ error: error.message });
    res.status(200).json({ message: 'Uploaded via signed URL', data });
  } catch (err) {
    console.error('uploadToSignedUrl failed:', err);
    res.status(500).json({ error: 'Internal Server Error' });
  }
};

// createSignedUrl
export const createSignedUrl = async (req, res) => {
  try {
    const { companyId, path, expiresIn = 60 } = req.body;
    if (!companyId || !path) return res.status(400).json({ error: 'Missing companyId or path' });

    const filePath = `private/${companyId}/${path}`;
    // ruleid: AIK_supabase_sdk_storage_path_traversal
    const { data, error } = await supabase.storage.from(BUCKET).createSignedUrl(filePath, expiresIn);
    if (error) return res.status(500).json({ error: error.message });
    res.status(200).json({ message: 'Signed URL created', data });
  } catch (err) {
    console.error('createSignedUrl failed:', err);
    res.status(500).json({ error: 'Internal Server Error' });
  }
};

// createSignedUrls
export const createSignedUrls = async (req, res) => {
  try {
    const { companyId, paths, expiresIn = 60 } = req.body;
    if (!companyId || !paths?.length) return res.status(400).json({ error: 'Missing companyId or paths' });

    const fullPaths = paths.map(p => `private/${companyId}/${p}`);
    // ruleid: AIK_supabase_sdk_storage_path_traversal
    const { data, error } = await supabase.storage.from(BUCKET).createSignedUrls(fullPaths, expiresIn);
    if (error) return res.status(500).json({ error: error.message });
    res.status(200).json({ message: 'Signed URLs created', data });
  } catch (err) {
    console.error('createSignedUrls failed:', err);
    res.status(500).json({ error: 'Internal Server Error' });
  }
};

// remove
export const removeAvatar = async (req, res) => {
  try {
    const { companyId, paths } = req.body;
    if (!companyId || !paths?.length) return res.status(400).json({ error: 'Missing companyId or paths' });

    const fullPaths = paths.map(p => `private/${companyId}/${p}`);
    // ruleid: AIK_supabase_sdk_storage_path_traversal
    const { data, error } = await supabase.storage.from(BUCKET).remove(fullPaths);
    if (error) return res.status(500).json({ error: error.message });
    res.status(200).json({ message: 'Files removed', data });
  } catch (err) {
    console.error('remove failed:', err);
    res.status(500).json({ error: 'Internal Server Error' });
  }
};

// move
export const moveAvatar = async (req, res) => {
  try {
    const { companyId, from, to } = req.body;
    if (!companyId || !from || !to) return res.status(400).json({ error: 'Missing companyId, from, or to' });

    const fromPath = `private/${companyId}/${from}`;
    const toPath = `private/${companyId}/${to}`;
    // ruleid: AIK_supabase_sdk_storage_path_traversal
    const { data, error } = await supabase.storage.from(BUCKET).move(fromPath, toPath);
    if (error) return res.status(500).json({ error: error.message });
    res.status(200).json({ message: 'File moved', data });
  } catch (err) {
    console.error('move failed:', err);
    res.status(500).json({ error: 'Internal Server Error' });
  }
};

// update
export const updateAvatar = async (req, res) => {
  try {
    const { companyId, path } = req.body;
    const file = req.file;
    if (!companyId || !path || !file) return res.status(400).json({ error: 'Missing companyId, path, or file' });

    const filePath = `private/${companyId}/${path}`;
    const { data, error } = await supabase.storage
      .from(BUCKET)
      // ruleid: AIK_supabase_sdk_storage_path_traversal
      .update(filePath, fs.createReadStream(file.path), { contentType: file.mimetype });

    fs.unlinkSync(file.path);
    if (error) return res.status(500).json({ error: error.message });
    res.status(200).json({ message: 'File updated', data });
  } catch (err) {
    console.error('update failed:', err);
    res.status(500).json({ error: 'Internal Server Error' });
  }
};

function function9(userId) {
  const normalized = path.normalize(userId);
  const resolved = path.join(baseDir, normalized);

  if (!resolved.startsWith(path.resolve(baseDir))) {
    return false;
  }
    const { data, error } = await supabase.storage
      .from(BUCKET)
      // ok: AIK_supabase_sdk_storage_path_traversal
      .update(userId, fs.createReadStream(file.path), { contentType: file.mimetype });
    return safeRead(filePath);
}

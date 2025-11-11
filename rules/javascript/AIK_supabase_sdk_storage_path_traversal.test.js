// controllers/avatarController.js
import { supabase } from '../supabaseClient.js';
import fs from 'fs';

export const uploadAvatar = async (req, res) => {
  try {
    const companyId = req.body.companyId;
    const file = req.file;

    if (!file || !companyId) {
      return res.status(400).json({ error: 'Missing companyId or file' });
    }

    // Build storage path
    const filePath = `private/${companyId}/${file.originalname}`;

    // Upload to Supabase Storage
    const { data, error } = await supabase.storage
      .from('avatars')
      // ruleid: AIK_supabase_sdk_storage_path_traversal
      .upload(filePath, fs.createReadStream(file.path), {
        cacheControl: '3600',
        upsert: false,
        contentType: file.mimetype
      });

    if (error) {
      console.error('Supabase upload error:', error);
      return res.status(500).json({ error: error.message });
    }

    // Optionally, clean up the temporary file
    fs.unlinkSync(file.path);

    return res.status(200).json({
      message: 'Avatar uploaded successfully',
      data
    });

  } catch (err) {
    console.error('Upload failed:', err);
    res.status(500).json({ error: 'Internal Server Error' });
  }
};

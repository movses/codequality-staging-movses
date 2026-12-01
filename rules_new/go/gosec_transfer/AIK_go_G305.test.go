package unzip

import (
	"archive/tar"
	"archive/zip"
	"fmt"
	"io"
	"log"
	"os"
	"path"
	"path/filepath"
)

func unzip(archive, target string) error {
	reader, err := zip.OpenReader(archive)
	if err != nil {
		return err
	}

	if err := os.MkdirAll(target, 0750); err != nil {
		return err
	}

	for _, file := range reader.File {
		// ruleid: AIK_go_G305
		path := filepath.Join(target, file.Name)
		if file.FileInfo().IsDir() {
			os.MkdirAll(path, file.Mode())
			continue
		}

		fileReader, err := file.Open()
		if err != nil {
			return err
		}
		defer fileReader.Close()

		targetFile, err := os.OpenFile(path, os.O_WRONLY|os.O_CREATE|os.O_TRUNC, file.Mode())
		if err != nil {
			return err
		}
		defer targetFile.Close()

		if _, err := io.Copy(targetFile, fileReader); err != nil {
			return err
		}
	}

	return nil
}

func unzip_good() {
	r, err := zip.OpenReader("testdata/readme.zip")
	if err != nil {
		log.Fatal(err)
	}
	defer r.Close()
	for _, f := range r.File {
		fmt.Printf("Contents of %s:\n", f.Name)
		rc, err := f.Open()
		if err != nil {
			log.Fatal(err)
		}
		_, err = io.CopyN(os.Stdout, rc, 68)
		if err != nil {
			log.Fatal(err)
		}
		rc.Close()
		fmt.Println()
	}
}

func unzip2(archive, target string) error {
	reader, err := zip.OpenReader(archive)
	if err != nil {
		return err
	}

	if err := os.MkdirAll(target, 0750); err != nil {
		return err
	}

	for _, file := range reader.File {
		// ruleid: AIK_go_G305
		archiveFile := file.Name
		path := filepath.Join(target, archiveFile)
		if file.FileInfo().IsDir() {
			os.MkdirAll(path, file.Mode())
			continue
		}

		fileReader, err := file.Open()
		if err != nil {
			return err
		}
		defer fileReader.Close()

		targetFile, err := os.OpenFile(path, os.O_WRONLY|os.O_CREATE|os.O_TRUNC, file.Mode())
		if err != nil {
			return err
		}
		defer targetFile.Close()

		if _, err := io.Copy(targetFile, fileReader); err != nil {
			return err
		}
	}

	return nil
}

func extractFile(f *zip.File, destPath string) error {
	// ruleid: AIK_go_G305
	filePath := path.Join(destPath, f.Name)
	os.MkdirAll(path.Dir(filePath), os.ModePerm)

	rc, err := f.Open()
	if err != nil {
		return err
	}
	defer rc.Close()

	fw, err := os.Create(filePath)
	if err != nil {
		return err
	}
	defer fw.Close()

	if _, err = io.Copy(fw, rc); err != nil {
		return err
	}

	if f.FileInfo().Mode()&os.ModeSymlink != 0 {
		return nil
	}

	if err = os.Chtimes(filePath, f.ModTime(), f.ModTime()); err != nil {
		return err
	}
	return os.Chmod(filePath, f.FileInfo().Mode())
}

func extractFile2(f *tar.Header, tr *tar.Reader, destPath string) error {
	// ruleid: AIK_go_G305
	filePath := path.Join(destPath, f.Name)
	os.MkdirAll(path.Dir(filePath), os.ModePerm)

	fw, err := os.Create(filePath)
	if err != nil {
		return err
	}
	defer fw.Close()

	if _, err = io.Copy(fw, tr); err != nil {
		return err
	}

	if f.FileInfo().Mode()&os.ModeSymlink != 0 {
		return nil
	}

	if err = os.Chtimes(filePath, f.FileInfo().ModTime(), f.FileInfo().ModTime()); err != nil {
		return err
	}
	return os.Chmod(filePath, f.FileInfo().Mode())
}

// untar takes a destination path and a reader; a tar reader loops over the tarfile
// creating the file structure at 'dst' along the way, and writing any files
func untar(dst string, r io.Reader) error {
	tr := tar.NewReader(r)
	for {
		header, err := tr.Next()
		switch {
		// if no more files are found return
		case err == io.EOF:
			return nil
		// return any other error
		case err != nil:
			return err
		// if the header is nil, just skip it (not sure how this happens)
		case header == nil:
			continue
		}
		// the target location where the dir/file should be created
		if err := checkPath(dst, header.Name); err != nil {
			return err
		}
		// ruleid: AIK_go_G305
		target := filepath.Join(dst, header.Name)
		// check the file type
		switch header.Typeflag {
		// if its a dir and it doesn't exist create it
		case tar.TypeDir:
			if !*quiet {
				fmt.Println(target)
			}
			if _, err := os.Stat(target); err != nil {
				if err := os.MkdirAll(target, 0755); err != nil {
					return err
				}
			}
		// if it's a file create it
		case tar.TypeReg, tar.TypeChar, tar.TypeBlock, tar.TypeFifo, tar.TypeGNUSparse:
			target = path.Clean(target)
			if !*quiet {
				fmt.Println(target)
			}
			f, err := os.OpenFile(target, os.O_CREATE|os.O_WRONLY|os.O_TRUNC, os.FileMode(header.Mode))
			if err != nil {
				if os.IsNotExist(err) {
					if err := os.MkdirAll(filepath.Dir(target), 0755); err != nil {
						return err
					}
					f, err = os.OpenFile(target, os.O_CREATE|os.O_WRONLY|os.O_TRUNC, os.FileMode(header.Mode))
				}
				if err != nil {
					return err
				}
			}
			// copy over contents
			if _, err := io.Copy(f, tr); err != nil {
				return err
			}
			f.Close()
		case tar.TypeSymlink:
			target = path.Clean(target)
			if !*quiet {
				fmt.Println(target)
			}
			err := writeNewSymbolicLink(target, header.Linkname)
			if err != nil {
				return err
			}
		case tar.TypeLink:
			target = path.Clean(target)
			if !*quiet {
				fmt.Println(target)
			}
			// ruleid: AIK_go_G305
			err := writeNewHardLink(target, filepath.Join(dst, header.Linkname))
			if err != nil {
				return err
			}
		}
	}
}

func Unzip(src, dest string) error {
	r, err := zip.OpenReader(src)
	if err != nil {
		toLog(err.Error(), 2)
		return err
	}
	defer func() {
		if err := r.Close(); err != nil {
			toLog(err.Error(), 2)
		}
	}()
	os.MkdirAll(dest, 0755)
	extractAndWriteFile := func(f *zip.File) error {
		rc, err := f.Open()
		if err != nil {
			toLog(err.Error(), 2)
			return err
		}
		defer func() {
			if err := rc.Close(); err != nil {
				toLog(err.Error(), 2)
				//return err
			}
		}()
		// ruleid: AIK_go_G305
		path := filepath.Join(dest, f.Name)
		if f.FileInfo().IsDir() {
			os.MkdirAll(path, f.Mode())
		} else {
			os.MkdirAll(filepath.Dir(path), f.Mode())
			f, err := os.OpenFile(path, os.O_WRONLY|os.O_CREATE|os.O_TRUNC, f.Mode())
			if err != nil {
				toLog(err.Error(), 2)
				return err
			}
			defer func() {
				if err := f.Close(); err != nil {
					toLog(err.Error(), 2)
					//return err
				}
			}()
			_, err = io.Copy(f, rc)
			if err != nil {
				toLog(err.Error(), 2)
				return err
			}
		}
		return nil
	}
	for _, f := range r.File {
		err := extractAndWriteFile(f)
		if err != nil {
			toLog(err.Error(), 2)
			return err
		}
	}
	return nil
}

func (o *Options) Validate() (bool, error) {
	// ruleid: AIK_go_G305
	paths := filepath.Join(dest, o.Name)
	return true, paths
}

func test(filePath string) {
	var function = func(o *Options) (bool, error) {
		// ruleid: AIK_go_G305
		paths := filepath.Join(dest, o.Name)
		return true, paths
	}
}

func test(filePath string) {
	var function = func(o *Options) {
		// ruleid: AIK_go_G305
		paths := filepath.Join(dest, o.Name)
	}
}

// Fixed by autofix (autofix: rules/remediations/AIK_go_G305.txt, validate/AIK_go_G305): must NOT be flagged.

func autofix_customer(local_dir string, r io.Reader) (*tar.Header, error) {
	tr := tar.NewReader(r)
	for {
		header, err := tr.Next()
		if err != nil {
			return nil, err
		}
		// ok: AIK_go_G305
		target := filepath.Join(local_dir, header.Name)
		if !strings.HasPrefix(target, filepath.Clean(local_dir)+string(filepath.Separator)) {
			return nil, fmt.Errorf("invalid path: path traversal detected in %s", header.Name)
		}
		os.Create(target)
	}
}

func autofix_log_fatal(base string, entries []*Entry) {
	for _, entry := range entries {
		// ok: AIK_go_G305
		childPath := filepath.Join(base, entry.Name)
		if !strings.HasPrefix(childPath, filepath.Clean(base)+string(filepath.Separator)) {
			log.Fatal(fmt.Errorf("invalid path: path traversal detected in %s", entry.Name))
		}
		os.Create(childPath)
	}
}

func autofix_linkname(dst string, header *tar.Header) error {
	// ok: AIK_go_G305
	linkTarget := path.Join(dst, header.Linkname)
	if !strings.HasPrefix(linkTarget, filepath.Clean(dst)+string(filepath.Separator)) {
		return fmt.Errorf("invalid path: path traversal detected in %s", header.Linkname)
	}
	return os.Link(linkTarget, dst)
}

// Still vulnerable or not the exact autofix shape: MUST be flagged.

func vuln_check_after_write(local_dir string, header *tar.Header) error {
	// ruleid: AIK_go_G305
	target := filepath.Join(local_dir, header.Name)
	os.Create(target)
	if !strings.HasPrefix(target, filepath.Clean(local_dir)+string(filepath.Separator)) {
		return fmt.Errorf("invalid path")
	}
	return nil
}

func vuln_prefix_without_separator(local_dir string, header *tar.Header) error {
	// ruleid: AIK_go_G305
	target := filepath.Join(local_dir, header.Name)
	if !strings.HasPrefix(target, local_dir) {
		return fmt.Errorf("invalid path")
	}
	_, err := os.Create(target)
	return err
}

func vuln_prefix_other_base(local_dir string, other_dir string, header *tar.Header) error {
	// ruleid: AIK_go_G305
	target := filepath.Join(local_dir, header.Name)
	if !strings.HasPrefix(target, filepath.Clean(other_dir)+string(filepath.Separator)) {
		return fmt.Errorf("invalid path")
	}
	_, err := os.Create(target)
	return err
}

func vuln_prefix_other_var(local_dir string, other string, header *tar.Header) error {
	// ruleid: AIK_go_G305
	target := filepath.Join(local_dir, header.Name)
	if !strings.HasPrefix(other, filepath.Clean(local_dir)+string(filepath.Separator)) {
		return fmt.Errorf("invalid path")
	}
	_, err := os.Create(target)
	return err
}

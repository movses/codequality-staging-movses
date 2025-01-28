import tarfile

def safe_tar(tarFile):
    tar = tarfile.open(name=tarFile, mode='r')
    for tarObjs in tar:
    # ok: AIK_python_tarfile_unsafe_extract
        tar.extract(tarObjs, filter="data")

def unsafe_tar(self):
    for filename in ['images', 'annotation', 'lists']:
        tar_filename = filename + '.tar'
        url = self.download_url_prefix + '/' + tar_filename
        download_url(url, self.root, tar_filename, None)
        print('Extracting downloaded file: ' + join(self.root, tar_filename))
        with tarfile.open(join(self.root, tar_filename), 'r') as tar_file:
    # ruleid: AIK_python_tarfile_unsafe_extract
            tar_file.extractall(self.root)
        os.remove(join(self.root, tar_filename))

def unsafe_with_bad_filter():
    tar = tarfile.open(name=tarFile, mode='r')
    for tarObjs in tar:
    # ruleid: AIK_python_tarfile_unsafe_extract
        tar.extract(tarObjs, filter="fully_trusted")

def safe_tar2():
    tar = tarfile.open(name=tarFile, mode='r')
    for tarObjs in tar:
    # ok: AIK_python_tarfile_unsafe_extract
        tar.extract(tarObjs, filter="tar")

def safe_tar3():
    tar = tarfile.open(name=tarFile, mode='r')
    for tarObjs in tar:
    # ok: AIK_python_tarfile_unsafe_extract
        tar.extractall(path="./safe_system_path")
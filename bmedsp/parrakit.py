def _grab_file(filename, site_url="https://parralab.org/teaching/biomed-dsp/"):
    """
    used in grab_mat() and grab_wav() methods
    """
    import requests
    import io

    PARENT = site_url
    FILENAME = filename
    FULLPATH = PARENT+FILENAME
    print(FULLPATH)

    response = requests.get(FULLPATH)
    data_stream = io.BytesIO(response.content)

    return data_stream


def grab_mat(mat_file):
    """
    returns: matlab file data and metadata
    """
    from scipy import io as sio

    data_stream = _grab_file(mat_file)
    mat_contents = sio.loadmat(data_stream)
    print(mat_contents.keys())
    if '__header__' in mat_contents:
        print(mat_contents['__header__'])

    return mat_contents


def grab_wav(wav_file):
    """
    returns: sample rate (fs) and wav file data (data)
    """
    from scipy import io as sio

    audio_bytes = _grab_file(wav_file)
    fs, data = sio.wavfile.read(audio_bytes)

    return fs, data

import hashlib


malware_signatures = {

    "abcd1234": "Trojan",

    "xyz5678": "Ransomware"

}


def generate_hash(filepath):

    sha256 = hashlib.sha256()

    with open(filepath, 'rb') as file:

        while chunk := file.read(4096):

            sha256.update(chunk)

    return sha256.hexdigest()


def check_signature(file_hash):

    if file_hash in malware_signatures:

        return malware_signatures[file_hash]

    return "Safe File"


def scan_file(filepath):

    file_hash = generate_hash(filepath)

    result = check_signature(file_hash)

    return {

        "hash": file_hash,

        "result": result

    }
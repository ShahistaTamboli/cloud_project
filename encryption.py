from cryptography.fernet import Fernet

key = b'3upwHmXTGGAggl0xL96MQ9YXrJhLR7z_rhyyUEY8lsY='

cipher = Fernet(key)

def encrypt(data):
    return cipher.encrypt(data)

def decrypt(data):
    return cipher.decrypt(data)

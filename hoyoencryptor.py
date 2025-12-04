from Crypto.Cipher import PKCS1_v1_5
from Crypto.PublicKey import RSA
import base64

PUBLIC_KEY_B64 = "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA4PMS2JVMwBsOIrYWRluYwEiFZL7Aphtm9z5Eu/anzJ09nB00uhW+ScrDWFECPwpQto/GlOJYCUwVM/raQpAj/xvcjK5tNVzzK94mhk+j9RiQ+aWHaTXmOgurhxSp3YbwlRDvOgcq5yPiTz0+kSeKZJcGeJ95bvJ+hJ/UMP0Zx2qB5PElZmiKvfiNqVUk8A8oxLJdBB5eCpqWV6CUqDKQKSQP4sM0mZvQ1Sr4UcACVcYgYnCbTZMWhJTWkrNXqI8TMomekgny3y+d6NX/cFa66jozFIF4HCX5aW8bp8C8vq2tFvFbleQ/Q3CU56EWWKMrOcpmFtRmC18s9biZBVR/8QIDAQAB"


class HoyoEncryptor:
    def __init__(self) -> None:
        rsa_key = RSA.import_key(base64.b64decode(PUBLIC_KEY_B64))
        self.cipher = PKCS1_v1_5.new(rsa_key)

    def encrypt(self, content: str) -> str:
        return base64.b64encode(self.cipher.encrypt(content.encode())).decode()

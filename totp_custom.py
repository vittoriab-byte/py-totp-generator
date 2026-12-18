import base64
import hashlib
import hmac
import struct
import time

def generate_totp(secret: str, interval: int=30, digits: int = 6) -> str:
    key = base64.b32decode(secret.replace(" ","").upper())
    counter = int(time.time()//interval)
    msg = struct.pack(">Q", counter)
    digest = hmac.new(key, msg, hashlib.sha1).digest()

    offset = digest[-1] & 0x0F
    code_int = struct.unpack(">I", digest[offset : offset + 4])[0] & 0x7FFFFFFF
    code = code_int % (10 ** digits)

    return str(code).zfill(digits)

if __name__ == "__main__":
        # Demo test secret (do NOT hardcode real secrets in production) 
        secret = "JBSWY3DPEHPK3PXP"
        print("Custom 2FA generator started (Ctrl+C to exit)")
        try:
            while True:
                code = generate_totp(secret)
                seconds_left = 30 - (int(time.time()%30))
                print(f"Code: {code} | refreshes in: {seconds_left:2d}s", end="\r")
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nStopped")
import time
import os
from uuid import UUID

def uuid7() -> UUID:
    """
    UUID7 üretir (RFC 9562).
    Zamana dayalı olduğu için veritabanında sıralı (performanslı) çalışır.
    """
    timestamp_ms = int(time.time() * 1000)
    random_bytes = os.urandom(10)
    random_int = int.from_bytes(random_bytes, 'big')
    rand_a = (random_int >> 62) & 0xFFF
    rand_b = random_int & 0x3FFFFFFFFFFFFFFF
    uuid_int = (timestamp_ms << 80) | (0x7 << 76) | (rand_a << 64) | (0b10 << 62) | rand_b
    return UUID(int=uuid_int)
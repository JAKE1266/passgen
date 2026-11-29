"""passgen —— 零依赖的密码与口令短语生成命令行工具。

::

    from passgen import generate_password, generate_passphrase

    generate_password(20)                     # 随机 20 位强密码
    generate_passphrase(5)                    # 五词口令短语
"""

from passgen.core.gen import (generate_password, generate_passphrase,
                              password_strength_bits, strength_bits)

__version__ = "1.0.1"

__all__ = ["generate_password", "generate_passphrase",
           "password_strength_bits", "strength_bits", "__version__"]

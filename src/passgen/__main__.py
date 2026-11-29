"""支持 ``python -m passgen`` 直接运行。"""

import sys

from passgen.cli import main

if __name__ == "__main__":
    sys.exit(main())

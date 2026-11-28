#!/usr/bin/env python3

__version__ = "0.0.15"

from . import arp
from . import cpu
from . import disk
from . import memory
from . import network
from . import os
from . import tcp
from . import udp
from . import graph
from . import utils

# only import jetson_orin_nano_super module if device is detected
if utils.is_jetson_orin_nano_super():
    from . import jetson_orin_nano_super

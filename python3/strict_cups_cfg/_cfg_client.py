#!/usr/bin/env python3

# Copyright (c) 2020-2021 Fpemud <fpemud@sina.com>
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.


import os
import pathlib
from ._util import Util


class ClientCfg:

    def __init__(self, cfg_dir):
        self._cfgPath = os.path.join(cfg_dir, "client.conf")

    @property
    def paths(self):
        return [
            self._cfgPath
        ]

    def check(self, auto_fix=False, error_callback=None):
        if error_callback is None:
            error_callback = Util.doNothing

        if pathlib.Path(self._cfgPath).read_text() != "ServerName /run/cups/cups.sock\n":
            if auto_fix:
                pathlib.Path(self._cfgPath).write_text("ServerName /run/cups/cups.sock\n")
            else:
                error_callback("\"%s\" has invalid content" % (self._cfgPath))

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
import re
import pathlib


class CupsClass:
    pass


class CupsPrinter:
    pass


class CupsClasses:

    def __init__(self, cfg_dir):
        self._path = os.path.join(cfg_dir, "classes.conf")

    @property
    def paths(self):
        return [
            self._path
        ]

    def get_classes(self):
        ret = []
        try:
            # FIXME
            pathlib.Path(self._path).read_text()
            ret.append(CupsClass())
        except FileNotFoundError:
            pass
        return ret


class CupsPrinters:

    def __init__(self, cfg_dir):
        self._path = os.path.join(cfg_dir, "printers.conf")

    @property
    def paths(self):
        return [
            self._path
        ]

    def get_printers(self):
        ret = []
        try:
            buf = pathlib.Path(self._path).read_text()
            for m in re.finditer(r"^<Printer (.*?)>", buf, re.M):
                ret.append(CupsPrinter())
        except FileNotFoundError:
            pass
        return ret

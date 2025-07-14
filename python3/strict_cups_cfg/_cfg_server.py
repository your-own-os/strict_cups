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


class ServerCfg:

    def __init__(self, cfg_dir):
        self._cfgPath = os.path.join(cfg_dir, "cupsd.conf")

    def is_using_pam(self):
        assert False

    @property
    def paths(self):
        return [
            self._cfgPath
        ]

    def get_listen(self):
        assert False

    def get_log_level(self):
        assert False

    def check(self):
        # check CHOST variable
        if self._obj.has_var("CHOST"):
            self._errorCallback("variable CHOST should not exist in %s" % (self._obj.path))

        # check/fix DISTDIR variable
        if self._obj.has_var("DISTDIR"):
            if not os.path.isdir(self._obj.path):
                # FIXME
                pass

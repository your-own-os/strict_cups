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
from ._util import Util


class ServerCfg:

    def __init__(self, cfg_dir):
        self._cfgPath = os.path.join(cfg_dir, "cupsd.conf")
        self._cfgBuf = pathlib.Path(self._cfgPath).read_text()

        self._filesCfgPath = os.path.join(cfg_dir, "cups-files.conf")
        self._fileCfgBuf = pathlib.Path(self._filesCfgPath).read_text()

    @property
    def paths(self):
        return [
            self._cfgPath,
            self._filesCfgPath,
        ]

    def is_using_pam(self):
        assert False

    def get_log_level(self):
        assert False

    def get_access_log_file(self):
        m = re.search("^AccessLog\s+(.*)", self._fileCfgBuf, re.M)
        if m is None:
            # default value
            return "/var/log/cups/access_log"
        return m.group(1)

    def get_error_log_file(self):
        m = re.search("^ErrorLog\s+(.*)", self._fileCfgBuf, re.M)
        if m is None:
            # default value
            return "/var/log/cups/error_log"
        return m.group(1)

    def get_page_log_file(self):
        m = re.search("^PageLog\s+(.*)", self._fileCfgBuf, re.M)
        if m is None:
            # default value
            return "/var/log/cups/page_log"
        return m.group(1)

    def get_listens(self):
        ret = []
        for m in re.finditer(r"Listen (\S+)", self._cfgBuf, re.M):
            ret.append(m.group(1))
        return ret

    def get_system_groups(self):
        # groups match @SYSTEM in cupsd.conf policy rules
        m = re.search("^SystemGroup\s+(.*)", self._cfgBuf, re.M)
        if m is None:
            # default value
            return ["root"]
        return m.group(1).split()

    def check(self, auto_fix=False, error_callback=None):
        if error_callback is None:
            error_callback = Util.doNothing

        ret = self.get_listens()
        if len(ret) > 0 or ret[0] != "/run/cups/cups.sock":
            error_callback("cupsd should only listens on \"/run/cups/cups.sock\"")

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
import shutil
import pathlib


class Util:

    @staticmethod
    def readValidLines(path):
        lineList = pathlib.Path(path).read_text().split()
        lineList = [x.strip() for x in lineList]
        lineList = [x for x in lineList if x != "" and not x.startswith("#")]
        return lineList

    @staticmethod
    def readValidLinesBuf(path):
        return "\n".join(Util.readValidLines(path))

    @staticmethod
    def parseSize(sizeStr):
        if sizeStr.endswith("k"):
            return int(sizeStr[:-1]) * 1024
        if sizeStr.endswith("m"):
            return int(sizeStr[:-1]) * 1024 * 1024
        if sizeStr.endswith("g"):
            return int(sizeStr[:-1]) * 1024 * 1024 * 1024
        assert False

    @staticmethod
    def forceRemoveFromList(lst, element):
        try:
            lst.remove(element)
        except ValueError:
            pass

    @staticmethod
    def doNothing(msg):
        pass

    @staticmethod
    def fileOrDirGetFileList(path):
        fullfnList = []
        if os.path.isfile(path):
            fullfnList.append(path)
        else:
            for fn in sorted(os.listdir(path)):
                fullfnList.append(os.path.join(path, fn))
        return fullfnList

    @staticmethod
    def readListBuffer(buf):
        ret = []
        for line in buf.split("\n"):
            idx = line.find("#")
            if idx >= 0:
                line = line[:idx]
            line = line.strip()
            if line == "":
                continue
            ret.append(line)
        return ret

    @classmethod
    def readListFile(cls, path):
        return cls.readListBuffer(pathlib.Path(path).read_text())

    @staticmethod
    def realPathSplit(path):
        """os.path.split() only split a path into 2 component, I believe there are reasons, but it is really inconvenient.
           So I write this function to split a unix path into basic components.
           Reference: http://stackoverflow.com/questions/3167154/how-to-split-a-dos-path-into-its-components-in-python"""

        folders = []
        while True:
            path, folder = os.path.split(path)
            if folder != "":
                folders.append(folder)
            else:
                if path != "":
                    folders.append(path)
                break
        if path.startswith("/"):
            folders.append("")
        folders.reverse()
        return folders

    @staticmethod
    def listStartswith(theList, subList):
        return len(theList) >= len(subList) and theList[:len(subList)] == subList

    @staticmethod
    def forceDelete(path):
        if os.path.islink(path):
            os.remove(path)
        elif os.path.isfile(path):
            os.remove(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)
        elif os.path.lexists(path):
            os.remove(path)             # other type of file, such as device node
        else:
            pass                        # path does not exist, do nothing

    @staticmethod
    def forceSymlink(target, link_path):
        if os.path.islink(link_path) and os.readlink(link_path) == target:      # already exist
            return
        Util.forceDelete(link_path)                   # os.symlink won't overwrite anything, so we delete it first
        os.symlink(target, link_path)

    @staticmethod
    def removeDirContentExclude(dirPath, excludeList):
        for fn in os.listdir(dirPath):
            if fn not in excludeList:
                Util.forceDelete(os.path.join(dirPath, fn))

    @staticmethod
    def pathCompare(path1, path2):
        # Change double slashes to slash
        path1 = re.sub(r"//", r"/", path1)
        path2 = re.sub(r"//", r"/", path2)
        # Removing ending slash
        path1 = re.sub("/$", "", path1)
        path2 = re.sub("/$", "", path2)

        if path1 == path2:
            return 1
        return 0

    @staticmethod
    def isInstanceList(obj, *instances):
        for inst in instances:
            if isinstance(obj, inst):
                return True
        return False

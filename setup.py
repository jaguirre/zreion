# -*- coding: utf-8 -*-
# Copyright (c) 2020 Paul La Plante
# Licensed under the MIT License

"""
Setup file for zreion.

Package metadata is in setup.cfg; this file only defines the Cython extension.
"""
import sys

from setuptools import setup, Extension

import numpy
from Cython.Build import cythonize


def _is_platform_mac():
    return sys.platform == "darwin"


def _is_platform_windows():
    return sys.platform == "win32"


# define cython compile args, depending on platform
if _is_platform_mac():
    extra_compile_args = ["-O3"]
    extra_link_args = []
elif _is_platform_windows():
    extra_compile_args = ["/Ox", "/openmp"]
    extra_link_args = ["/openmp"]
else:
    # gnu99: Cython 3 generates C99 code, and older gcc (e.g. 4.8) defaults to C89
    extra_compile_args = ["-O3", "-fopenmp", "-std=gnu99"]
    extra_link_args = ["-fopenmp"]

zreion_ext = Extension(
    "zreion._zreion",
    sources=["src/zreion/zreion.pyx"],
    define_macros=[
        ("NPY_NO_DEPRECATED_API", "NPY_1_7_API_VERSION"),
        ("CYTHON_TRACE_NOGIL", "1"),
    ],
    extra_compile_args=extra_compile_args,
    extra_link_args=extra_link_args,
    include_dirs=[numpy.get_include()],
)

if __name__ == "__main__":
    setup(
        ext_modules=cythonize([zreion_ext], language_level=3),
    )

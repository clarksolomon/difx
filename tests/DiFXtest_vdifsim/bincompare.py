#!/usr/bin/env python3

# ----------------------------------------------------------------------------------------------------------
# Authon: Solomon Clark
# Version: 0.1.0
# Filename: bincompare.py
# ----------------------------------------------------------------------------------------------------------
# Description: 
# This is a program meant to carry out the binary comparison functionality (that was previosly a part of 
# DiFXtest.py) by way of the high-level test manifest setup provided by config.py. 
#
# ----------------------------------------------------------------------------------------------------------

import os
import subprocess
import argparse
import logging
import configparser
from pathlib import Path

__title__ = "bincompare.py"
__version__ = "0.1.0"

logger = logging.getLogger(__name__)

def setup_logger():
    logger.debug("Starting logger setup...\n")

def get_testdir():
    return os.path.realpath(os.path.dirname(__file__))

def get_exp_path(root):
    return get_testdir() + "/" + root + "/"

def compare_results():

    # Self-comparison

    # Here we are comparing the produced results to the benchmark in each experiment directory

    return 

def compare_results_gpu_v_cpu():

    # GPU-CPU comparison

    # Here we are comparing tests that have the same datasets, but are executed using different computing methods

    return

def main():

    parser = argparse.ArgumentParser()
    parser.add_argument("--ver", "--version", action="store_true", help="Print version info for this file")
    parser.add_argument("-v", "--verbose", action="store_true", help="Print additional output information")
    parser.add_argument("-d", "--debug", action="store_true", help="Print debugging output information")
    parser.add_argument("-a", "--abstol", default=1e-6, help="Absolute tolerance for FITS file comparison (default = 1e-6)")
    parser.add_argument("-r", "-reltol", default=0.00, help="Relative tolerance for FITS file comparison (default = 0.0)")

    args = parser.parse_args()
    version = args.version
    verbose = args.verbose
    debug = args.debug
    abstol = args.abstol
    reltol = args.reltol

    if debug:
        log_level = logging.DEBUG
    elif verbose:
        log_level = logging.INFO
    else: 
        log_level = logging.WARNING

    logging.basicConfig(
        level=log_level,
        format="%(levelname)s in %(filename)s: %(message)s"
    )
    setup_logger()

if __name__ == "__main__":
    main()
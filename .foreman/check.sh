#!/bin/sh
exec python -m pytest -q -p no:cacheprovider tests --junitxml=reports/junit.xml

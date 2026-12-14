#!/usr/bin/env python3
"""경로 거리·면적 계산기 — 경도,위도 좌표열로 총 거리·둘레·면적(㎡·평)을 계산합니다. 현장 측량 메모 정리에 씁니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())

#!/usr/bin/env bash
# Usage: bash verify-all.sh /path/to/repo /path/to/empty-output-directory
set -euo pipefail
ROOT=${1:?'repository root required'}
OUT=${2:?'output directory required'}
ZC="$ROOT/results/zero-citation"
mkdir -p -- "$OUT"
export PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
run () {
  local script=$1 output=$2 shash=$3 ohash=$4 stored=${5:-}
  printf '%s  %s\n' "$shash" "$ZC/$script" | sha256sum -c -
  python3 "$ZC/$script" > "$OUT/$output"
  printf '%s  %s\n' "$ohash" "$OUT/$output" | sha256sum -c -
  if [[ -n $stored ]]; then cmp "$OUT/$output" "$ZC/$stored"; fi
}
run A4-reciprocity-verify.py A4-reciprocity-verify.out 27053d47407ddd4abe4f4f229242b18fb44cc6c15326ae2bb1fd3daa6c211814 29df1ee9b71bcfea2779683439d9af9f48fa94c29c522385cd1334e5d1a95127
run A5-moving-wall-verify.py A5-moving-wall-verification.txt 4e62b6771d0ffe17dda4c961e8c7f7bc535bde6557bf6730eb40247cecc87be8 24ae2c698c65b904bc5d7c01fd952a7c8262ce9404684c65cd453935728e5b50 A5-moving-wall-verification.txt
run B4-source_check.py B4-source_check.out 4db7cbe9ad36ade6d5d9fba0fc0cc324a1343284d0b8af86a6182a6e38e0c83d b841f33afc23ed565ec12ac5939d819e5fe8069c2b587abc1d68d6acfd29cc26 B4-source_check.out
run B8-verify.py B8-verify.out 4479598c9a393c3ec583dba39472fc3eb252f78a421fa1109e0732968578f77e 013ce0f18acc7c3a938b95d7aea5a1dbef1559660fa80741d901de156b2b981d B8-verify.out
run B9-verify.py B9-verify.out 49e73b33bbc0d1ddf9bffe336347d0c3284372059f8a5689bf3e2312137b64ed 2abfa3dfaea42dbad4635645e6c26c02ca83093f92264e5ba5d9e066fd8183ff B9-verify.out
run audit.py audit.out 338ece1c277965c39578adecd1f587f8565aba342e64fa3ef60eb69bb2098048 dc9e0f3275775d28bd1a907befe5896df5ef0d320b957c9ad28cb8850fdb687e audit.out
run check_b7.py check_b7.out fa971b1036c4d715ec13e6ac42c1f869b20b67d99b98e8909389c653ae21f97e 3319012225112ba0b29dc3a7d75b6c7482ba06bb3a0ac8b4e93280a2d5bc35b6 check_b7.out
run checks.py checks.out 536ccf73bf745d8c3d955837a672d197d810e04d1d75a5b9bbf5b2db8ee3ec87 2270b7d51935999a424340d9d62bc567a779aacb1840e9828113dcb768ea247b checks.out
run independent_audit.py independent_audit.out 8933f96620e29fa1d1b62cb6b4a16d3949478c6d8b24302ea664afe56da8ef6f 95a573b4a1429e9568af4aaf177e16e214c98fb58ad21ffc8f29dd456986091f independent_audit.out
run screen_check.py screen_check.out 83fbec7c557521550c4d759b89b2947a28f891d624e529c050db33ef303afe0d 223746af7f3e55aa99118ef99fe268815493902f7c8306cf49fc6721e66cc122 screen_check.out
run verify_b5.py verify_b5.out 9c4470a5d921541d22d464f21cf42401ec0f17910cd8746a1a1c0af029c61379 17012677e9168abacf9b64dbee53986f4c72f3c66cd12656e8f4c6ea257ed9f1 verify_b5.out
run verify_exact.py exact_output.txt 5db0517ef63cf943a359b7b272724357fd6a03904c7889fca7630f7b5fe040e1 705e164a46e52a71e3199003d390f2af8970f1bc4a517327d817d6f7a02f105b exact_output.txt
run verify_overlap.py verify_overlap.out a93fa998a92adfb40dca27436dbc60b8e9958e7418feb9d5ce425e48263af52a b8d6ad4acf4d0312bcb06dfcfe2f6056bf3e49307ee697d033af0d0a6ea02a9e verify_overlap.out
run wall_check.py wall_check.out a9908ca865ef6ee697a312e66390fab54df056a586a5117884402dff80246e6b afe2378c9c5ef0cae54e552a9689a89200c02796c5c720cc39687016670dd456 wall_check.out
printf 'ALL 14 SCRIPTS EXITED 0; ALL SCRIPT/OUTPUT HASHES MATCHED.\n'

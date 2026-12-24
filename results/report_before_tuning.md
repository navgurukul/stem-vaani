
## Recogniser: mms_1b_hin  (15977 clips)

Each cell: lines whose maths the recogniser heard back whole (token error rate, number of lines).

### Voice: mms

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 0.3% (98.0% tok, n=878) | 0.4% (97.8% tok, n=569) | 0.0% (97.8% tok, n=167) | 0.7% (98.8% tok, n=142) |
| numbers written out by hand | 1.2% (87.4% tok, n=896) | 0.9% (87.3% tok, n=579) | 1.2% (86.1% tok, n=171) | 2.7% (89.1% tok, n=146) |
| stem-vaani before it saw the set | 3.6% (59.6% tok, n=329) | – | 5.0% (58.5% tok, n=179) | 2.0% (60.8% tok, n=150) |
| stem-vaani (rules) | 4.5% (60.5% tok, n=943) | 5.0% (61.6% tok, n=614) | 4.5% (58.2% tok, n=179) | 2.0% (59.6% tok, n=150) |
| reference reading (ceiling) | 4.1% (60.0% tok, n=943) | 4.7% (61.5% tok, n=614) | 3.9% (57.2% tok, n=179) | 2.0% (58.6% tok, n=150) | 

### Voice: pratham

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 2.3% (64.3% tok, n=944) | 2.4% (63.1% tok, n=614) | 2.8% (64.9% tok, n=180) | 1.3% (67.3% tok, n=150) |
| numbers written out by hand | 2.3% (65.0% tok, n=944) | 2.1% (63.9% tok, n=614) | 2.8% (65.9% tok, n=180) | 2.7% (67.2% tok, n=150) |
| NVIDIA NeMo Hindi rules | 7.3% (60.4% tok, n=944) | 8.8% (57.3% tok, n=614) | 5.0% (65.7% tok, n=180) | 4.0% (63.8% tok, n=150) |
| 1.5B LLM rewrite | 2.5% (74.9% tok, n=944) | 2.1% (75.9% tok, n=614) | 3.9% (70.4% tok, n=180) | 2.7% (76.8% tok, n=150) |
| 7B LLM rewrite | 4.6% (67.7% tok, n=944) | 5.0% (68.9% tok, n=614) | 3.9% (64.0% tok, n=180) | 3.3% (68.4% tok, n=150) |
| 7B LLM, 24 examples | 5.3% (61.5% tok, n=944) | 5.5% (62.4% tok, n=614) | 6.1% (61.1% tok, n=180) | 3.3% (59.2% tok, n=150) |
| stem-vaani before it saw the set | 10.9% (48.8% tok, n=330) | – | 11.7% (50.1% tok, n=180) | 10.0% (47.5% tok, n=150) |
| stem-vaani (rules) | 12.9% (48.7% tok, n=944) | 13.4% (49.8% tok, n=614) | 11.7% (48.7% tok, n=180) | 12.7% (45.4% tok, n=150) |
| reference reading (ceiling) | 12.2% (47.1% tok, n=944) | 11.9% (47.8% tok, n=614) | 13.3% (48.9% tok, n=180) | 12.0% (43.2% tok, n=150) | 

### Voice: priyamvada

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 1.9% (66.7% tok, n=944) | 2.0% (65.7% tok, n=614) | 1.7% (67.5% tok, n=180) | 2.0% (68.4% tok, n=150) |
| numbers written out by hand | 2.1% (67.2% tok, n=944) | 2.1% (66.9% tok, n=614) | 2.8% (67.6% tok, n=180) | 1.3% (67.8% tok, n=150) |
| stem-vaani before it saw the set | 8.2% (51.4% tok, n=330) | – | 10.6% (52.6% tok, n=180) | 5.3% (50.2% tok, n=150) |
| stem-vaani (rules) | 9.3% (51.6% tok, n=944) | 9.6% (52.6% tok, n=614) | 10.6% (51.0% tok, n=180) | 6.7% (49.1% tok, n=150) |
| reference reading (ceiling) | 9.3% (51.7% tok, n=944) | 9.0% (53.1% tok, n=614) | 12.8% (51.2% tok, n=180) | 6.7% (47.9% tok, n=150) | 

### By kind of content, voice pratham, all lines

| text given to the voice | cat:alg | cat:arith | cat:chem | cat:frac | cat:geo | cat:hard | cat:phys | cat:sent | cat:unit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| written line as is | 1.5% (55.8% tok, n=136) | 2.9% (56.2% tok, n=207) | 0.7% (77.1% tok, n=143) | 0.0% (55.8% tok, n=70) | 0.0% (62.0% tok, n=63) | 16.4% (62.9% tok, n=67) | 0.0% (69.1% tok, n=62) | 1.6% (62.4% tok, n=63) | 0.8% (82.9% tok, n=133) |
| numbers written out by hand | 0.7% (57.5% tok, n=136) | 2.4% (57.2% tok, n=207) | 0.7% (81.1% tok, n=143) | 0.0% (58.2% tok, n=70) | 1.6% (63.4% tok, n=63) | 20.9% (56.1% tok, n=67) | 0.0% (70.2% tok, n=62) | 0.0% (59.7% tok, n=63) | 0.0% (77.4% tok, n=133) |
| NVIDIA NeMo Hindi rules | 0.7% (60.5% tok, n=136) | 2.9% (58.0% tok, n=207) | 8.4% (65.8% tok, n=143) | 8.6% (46.1% tok, n=70) | 0.0% (65.4% tok, n=63) | 23.9% (50.4% tok, n=67) | 1.6% (68.7% tok, n=62) | 3.2% (59.4% tok, n=63) | 18.8% (59.7% tok, n=133) |
| 1.5B LLM rewrite | 3.7% (68.8% tok, n=136) | 1.9% (77.4% tok, n=207) | 0.7% (89.6% tok, n=143) | 0.0% (69.2% tok, n=70) | 0.0% (74.8% tok, n=63) | 14.9% (68.2% tok, n=67) | 0.0% (77.2% tok, n=62) | 0.0% (64.6% tok, n=63) | 3.0% (71.6% tok, n=133) |
| 7B LLM rewrite | 2.2% (63.6% tok, n=136) | 2.4% (72.5% tok, n=207) | 2.1% (77.3% tok, n=143) | 0.0% (72.6% tok, n=70) | 1.6% (69.0% tok, n=63) | 23.9% (56.4% tok, n=67) | 0.0% (66.6% tok, n=62) | 0.0% (59.0% tok, n=63) | 11.3% (59.1% tok, n=133) |
| 7B LLM, 24 examples | 4.4% (59.3% tok, n=136) | 1.4% (68.5% tok, n=207) | 0.7% (72.3% tok, n=143) | 7.1% (45.0% tok, n=70) | 3.2% (63.4% tok, n=63) | 23.9% (48.9% tok, n=67) | 3.2% (63.3% tok, n=62) | 4.8% (56.6% tok, n=63) | 9.0% (53.9% tok, n=133) |
| stem-vaani before it saw the set | 8.5% (46.2% tok, n=47) | 11.9% (52.5% tok, n=42) | 0.0% (65.2% tok, n=41) | 28.1% (31.6% tok, n=32) | 6.2% (56.2% tok, n=32) | 33.3% (46.4% tok, n=27) | 3.2% (42.7% tok, n=31) | 3.2% (47.2% tok, n=31) | 10.6% (42.3% tok, n=47) |
| stem-vaani (rules) | 5.9% (52.1% tok, n=136) | 10.1% (43.6% tok, n=207) | 2.1% (66.0% tok, n=143) | 24.3% (34.5% tok, n=70) | 6.3% (53.2% tok, n=63) | 35.8% (36.7% tok, n=67) | 3.2% (45.5% tok, n=62) | 4.8% (43.6% tok, n=63) | 30.1% (37.3% tok, n=133) |
| reference reading (ceiling) | 4.4% (46.9% tok, n=136) | 7.2% (44.7% tok, n=207) | 2.1% (66.1% tok, n=143) | 22.9% (30.6% tok, n=70) | 9.5% (46.6% tok, n=63) | 41.8% (34.1% tok, n=67) | 0.0% (45.7% tok, n=62) | 6.3% (44.9% tok, n=63) | 27.8% (39.2% tok, n=133) | 

### By kind of line, voice pratham

| text given to the voice | line:clean | line:noisy | line:hard |
|---|---:|---:|---:|
| written line as is | 1.5% (64.9% tok, n=550) | 0.7% (63.6% tok, n=306) | 13.6% (62.5% tok, n=88) |
| numbers written out by hand | 1.3% (65.7% tok, n=550) | 0.3% (64.8% tok, n=306) | 15.9% (59.2% tok, n=88) |
| NVIDIA NeMo Hindi rules | 6.0% (62.5% tok, n=550) | 5.9% (58.9% tok, n=306) | 20.5% (49.2% tok, n=88) |
| 1.5B LLM rewrite | 1.5% (75.9% tok, n=550) | 1.3% (75.4% tok, n=306) | 13.6% (63.8% tok, n=88) |
| 7B LLM rewrite | 2.7% (70.2% tok, n=550) | 2.9% (66.4% tok, n=306) | 21.6% (51.8% tok, n=88) |
| 7B LLM, 24 examples | 3.8% (61.7% tok, n=550) | 3.3% (63.5% tok, n=306) | 21.6% (49.2% tok, n=88) |
| stem-vaani before it saw the set | 9.8% (50.4% tok, n=194) | 6.8% (47.5% tok, n=88) | 22.9% (43.3% tok, n=48) |
| stem-vaani (rules) | 12.0% (49.4% tok, n=550) | 9.5% (49.7% tok, n=306) | 30.7% (37.0% tok, n=88) |
| reference reading (ceiling) | 10.0% (48.1% tok, n=550) | 8.8% (47.9% tok, n=306) | 37.5% (34.4% tok, n=88) | 


## Recogniser: whisper_hindi_vasista  (15977 clips)

Each cell: lines whose maths the recogniser heard back whole (token error rate, number of lines).

### Voice: mms

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 0.3% (97.9% tok, n=878) | 0.4% (98.0% tok, n=569) | 0.0% (97.5% tok, n=167) | 0.7% (98.2% tok, n=142) |
| numbers written out by hand | 2.3% (83.2% tok, n=896) | 1.9% (82.3% tok, n=579) | 1.8% (85.1% tok, n=171) | 4.8% (83.8% tok, n=146) |
| stem-vaani before it saw the set | 15.2% (54.9% tok, n=329) | – | 14.0% (55.7% tok, n=179) | 16.7% (53.9% tok, n=150) |
| stem-vaani (rules) | 17.1% (56.0% tok, n=943) | 16.9% (58.0% tok, n=614) | 15.6% (53.9% tok, n=179) | 19.3% (52.5% tok, n=150) |
| reference reading (ceiling) | 17.4% (55.6% tok, n=943) | 16.6% (57.7% tok, n=614) | 17.3% (52.3% tok, n=179) | 20.7% (52.7% tok, n=150) | 

### Voice: pratham

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 5.4% (63.5% tok, n=944) | 5.5% (62.2% tok, n=614) | 5.6% (64.2% tok, n=180) | 4.7% (66.4% tok, n=150) |
| numbers written out by hand | 5.6% (62.5% tok, n=944) | 5.5% (61.2% tok, n=614) | 6.1% (62.5% tok, n=180) | 5.3% (66.2% tok, n=150) |
| NVIDIA NeMo Hindi rules | 13.5% (59.7% tok, n=944) | 14.2% (58.9% tok, n=614) | 12.8% (59.4% tok, n=180) | 11.3% (62.6% tok, n=150) |
| 1.5B LLM rewrite | 3.1% (68.6% tok, n=944) | 2.4% (69.6% tok, n=614) | 5.6% (66.4% tok, n=180) | 2.7% (68.4% tok, n=150) |
| 7B LLM rewrite | 7.8% (62.4% tok, n=944) | 7.5% (63.8% tok, n=614) | 9.4% (58.3% tok, n=180) | 7.3% (62.8% tok, n=150) |
| 7B LLM, 24 examples | 10.0% (61.1% tok, n=944) | 9.9% (62.3% tok, n=614) | 10.6% (57.9% tok, n=180) | 9.3% (61.1% tok, n=150) |
| stem-vaani before it saw the set | 27.3% (46.1% tok, n=330) | – | 28.3% (45.9% tok, n=180) | 26.0% (46.4% tok, n=150) |
| stem-vaani (rules) | 29.1% (47.4% tok, n=944) | 28.2% (49.1% tok, n=614) | 30.0% (45.1% tok, n=180) | 32.0% (45.0% tok, n=150) |
| reference reading (ceiling) | 28.5% (46.6% tok, n=944) | 27.9% (47.8% tok, n=614) | 30.0% (44.5% tok, n=180) | 29.3% (45.3% tok, n=150) | 

### Voice: priyamvada

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 4.4% (64.0% tok, n=944) | 4.7% (63.0% tok, n=614) | 3.9% (64.3% tok, n=180) | 4.0% (66.6% tok, n=150) |
| numbers written out by hand | 5.1% (65.4% tok, n=944) | 5.4% (63.9% tok, n=614) | 5.0% (65.1% tok, n=180) | 4.0% (70.1% tok, n=150) |
| stem-vaani before it saw the set | 19.1% (47.9% tok, n=330) | – | 20.0% (47.3% tok, n=180) | 18.0% (48.5% tok, n=150) |
| stem-vaani (rules) | 21.7% (48.2% tok, n=944) | 22.1% (49.4% tok, n=614) | 20.0% (46.0% tok, n=180) | 22.0% (47.0% tok, n=150) |
| reference reading (ceiling) | 21.0% (49.1% tok, n=944) | 21.5% (50.1% tok, n=614) | 20.6% (48.6% tok, n=180) | 19.3% (46.6% tok, n=150) | 

### By kind of content, voice pratham, all lines

| text given to the voice | cat:alg | cat:arith | cat:chem | cat:frac | cat:geo | cat:hard | cat:phys | cat:sent | cat:unit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| written line as is | 2.2% (55.4% tok, n=136) | 11.1% (54.6% tok, n=207) | 0.0% (80.5% tok, n=143) | 1.4% (58.8% tok, n=70) | 1.6% (64.6% tok, n=63) | 29.9% (58.3% tok, n=67) | 0.0% (71.4% tok, n=62) | 3.2% (55.8% tok, n=63) | 0.8% (70.4% tok, n=133) |
| numbers written out by hand | 2.9% (53.7% tok, n=136) | 12.6% (49.9% tok, n=207) | 0.7% (82.5% tok, n=143) | 1.4% (56.2% tok, n=70) | 1.6% (66.2% tok, n=63) | 26.9% (54.5% tok, n=67) | 0.0% (72.0% tok, n=62) | 3.2% (56.0% tok, n=63) | 0.0% (68.9% tok, n=133) |
| NVIDIA NeMo Hindi rules | 0.7% (54.6% tok, n=136) | 10.1% (57.3% tok, n=207) | 0.7% (79.2% tok, n=143) | 4.3% (68.8% tok, n=70) | 1.6% (63.6% tok, n=63) | 38.8% (39.4% tok, n=67) | 0.0% (69.5% tok, n=62) | 9.5% (50.4% tok, n=63) | 51.1% (33.3% tok, n=133) |
| 1.5B LLM rewrite | 2.2% (52.1% tok, n=136) | 1.4% (75.6% tok, n=207) | 0.0% (92.3% tok, n=143) | 2.9% (63.8% tok, n=70) | 0.0% (68.4% tok, n=63) | 16.4% (62.5% tok, n=67) | 0.0% (68.7% tok, n=62) | 3.2% (62.0% tok, n=63) | 6.0% (60.8% tok, n=133) |
| 7B LLM rewrite | 1.5% (54.4% tok, n=136) | 3.4% (62.8% tok, n=207) | 0.7% (86.7% tok, n=143) | 1.4% (67.5% tok, n=70) | 3.2% (66.2% tok, n=63) | 26.9% (55.3% tok, n=67) | 6.5% (58.2% tok, n=62) | 4.8% (51.7% tok, n=63) | 27.1% (40.1% tok, n=133) |
| 7B LLM, 24 examples | 2.9% (52.3% tok, n=136) | 2.4% (64.7% tok, n=207) | 0.7% (89.6% tok, n=143) | 21.4% (67.2% tok, n=70) | 7.9% (64.0% tok, n=63) | 35.8% (43.9% tok, n=67) | 1.6% (53.9% tok, n=62) | 9.5% (53.0% tok, n=63) | 24.8% (31.3% tok, n=133) |
| stem-vaani before it saw the set | 4.3% (36.4% tok, n=47) | 26.2% (41.2% tok, n=42) | 2.4% (86.9% tok, n=41) | 21.9% (62.6% tok, n=32) | 18.8% (49.2% tok, n=32) | 55.6% (34.5% tok, n=27) | 12.9% (39.9% tok, n=31) | 29.0% (36.8% tok, n=31) | 74.5% (9.5% tok, n=47) |
| stem-vaani (rules) | 4.4% (43.1% tok, n=136) | 23.7% (41.7% tok, n=207) | 0.7% (86.6% tok, n=143) | 35.7% (59.9% tok, n=70) | 17.5% (46.2% tok, n=63) | 56.7% (27.3% tok, n=67) | 19.4% (39.5% tok, n=62) | 34.9% (36.3% tok, n=63) | 83.5% (5.5% tok, n=133) |
| reference reading (ceiling) | 5.9% (41.4% tok, n=136) | 23.7% (40.3% tok, n=207) | 0.7% (86.7% tok, n=143) | 25.7% (55.6% tok, n=70) | 17.5% (45.8% tok, n=63) | 58.2% (27.7% tok, n=67) | 16.1% (39.7% tok, n=62) | 31.7% (37.6% tok, n=63) | 85.0% (5.1% tok, n=133) | 

### By kind of line, voice pratham

| text given to the voice | line:clean | line:noisy | line:hard |
|---|---:|---:|---:|
| written line as is | 3.8% (64.7% tok, n=550) | 2.3% (62.5% tok, n=306) | 26.1% (56.6% tok, n=88) |
| numbers written out by hand | 4.4% (62.8% tok, n=550) | 3.3% (63.4% tok, n=306) | 21.6% (54.6% tok, n=88) |
| NVIDIA NeMo Hindi rules | 13.3% (62.2% tok, n=550) | 7.8% (59.2% tok, n=306) | 34.1% (40.6% tok, n=88) |
| 1.5B LLM rewrite | 2.0% (68.7% tok, n=550) | 1.6% (70.6% tok, n=306) | 14.8% (58.2% tok, n=88) |
| 7B LLM rewrite | 6.4% (61.6% tok, n=550) | 4.9% (65.5% tok, n=306) | 27.3% (54.1% tok, n=88) |
| 7B LLM, 24 examples | 7.6% (61.2% tok, n=550) | 7.5% (64.0% tok, n=306) | 33.0% (45.2% tok, n=88) |
| stem-vaani before it saw the set | 27.3% (45.2% tok, n=194) | 15.9% (51.4% tok, n=88) | 47.9% (36.1% tok, n=48) |
| stem-vaani (rules) | 28.2% (47.8% tok, n=550) | 24.2% (50.1% tok, n=306) | 52.3% (30.4% tok, n=88) |
| reference reading (ceiling) | 27.3% (47.0% tok, n=550) | 23.9% (49.2% tok, n=306) | 52.3% (29.6% tok, n=88) | 


## Recogniser: whisper_large_v3  (15977 clips)

Each cell: lines whose maths the recogniser heard back whole (token error rate, number of lines).

### Voice: mms

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 0.3% (98.4% tok, n=878) | 0.4% (98.5% tok, n=569) | 0.0% (97.6% tok, n=167) | 0.7% (98.7% tok, n=142) |
| numbers written out by hand | 3.0% (86.3% tok, n=896) | 3.5% (87.8% tok, n=579) | 1.2% (83.3% tok, n=171) | 3.4% (85.4% tok, n=146) |
| stem-vaani before it saw the set | 11.9% (45.2% tok, n=329) | – | 14.0% (43.7% tok, n=179) | 9.3% (46.9% tok, n=150) |
| stem-vaani (rules) | 14.2% (45.6% tok, n=943) | 15.3% (46.2% tok, n=614) | 14.0% (43.5% tok, n=179) | 10.0% (46.2% tok, n=150) |
| reference reading (ceiling) | 14.1% (45.5% tok, n=943) | 14.8% (46.5% tok, n=614) | 13.4% (42.8% tok, n=179) | 12.0% (45.6% tok, n=150) | 

### Voice: pratham

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 11.7% (44.4% tok, n=944) | 14.2% (42.0% tok, n=614) | 8.9% (45.0% tok, n=180) | 4.7% (50.8% tok, n=150) |
| numbers written out by hand | 14.1% (44.5% tok, n=944) | 17.8% (41.8% tok, n=614) | 8.9% (46.6% tok, n=180) | 5.3% (50.2% tok, n=150) |
| NVIDIA NeMo Hindi rules | 20.8% (44.5% tok, n=944) | 24.8% (37.6% tok, n=614) | 13.3% (58.9% tok, n=180) | 13.3% (48.6% tok, n=150) |
| 1.5B LLM rewrite | 4.4% (66.7% tok, n=944) | 4.7% (68.4% tok, n=614) | 5.0% (62.6% tok, n=180) | 2.7% (66.4% tok, n=150) |
| 7B LLM rewrite | 9.5% (50.9% tok, n=944) | 9.1% (51.4% tok, n=614) | 11.1% (45.9% tok, n=180) | 9.3% (54.7% tok, n=150) |
| 7B LLM, 24 examples | 17.8% (40.6% tok, n=944) | 18.2% (41.5% tok, n=614) | 16.7% (38.3% tok, n=180) | 17.3% (40.6% tok, n=150) |
| stem-vaani before it saw the set | 41.2% (19.8% tok, n=330) | – | 42.8% (20.4% tok, n=180) | 39.3% (19.1% tok, n=150) |
| stem-vaani (rules) | 48.2% (16.5% tok, n=944) | 51.5% (15.3% tok, n=614) | 42.8% (19.3% tok, n=180) | 41.3% (17.0% tok, n=150) |
| reference reading (ceiling) | 47.4% (17.5% tok, n=944) | 49.5% (17.0% tok, n=614) | 40.6% (20.6% tok, n=180) | 46.7% (15.6% tok, n=150) | 

### Voice: priyamvada

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 13.8% (45.3% tok, n=944) | 15.5% (44.8% tok, n=614) | 13.3% (44.1% tok, n=180) | 7.3% (48.2% tok, n=150) |
| numbers written out by hand | 15.0% (44.8% tok, n=944) | 17.8% (42.8% tok, n=614) | 12.8% (44.4% tok, n=180) | 6.7% (51.1% tok, n=150) |
| stem-vaani before it saw the set | 39.7% (22.6% tok, n=330) | – | 41.7% (22.1% tok, n=180) | 37.3% (23.1% tok, n=150) |
| stem-vaani (rules) | 45.1% (19.1% tok, n=944) | 47.9% (18.7% tok, n=614) | 42.2% (19.3% tok, n=180) | 37.3% (20.2% tok, n=150) |
| reference reading (ceiling) | 41.0% (23.2% tok, n=944) | 43.3% (24.2% tok, n=614) | 39.4% (21.8% tok, n=180) | 33.3% (21.8% tok, n=150) | 

### By kind of content, voice pratham, all lines

| text given to the voice | cat:alg | cat:arith | cat:chem | cat:frac | cat:geo | cat:hard | cat:phys | cat:sent | cat:unit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| written line as is | 20.6% (28.6% tok, n=136) | 20.3% (32.6% tok, n=207) | 10.5% (55.0% tok, n=143) | 1.4% (44.0% tok, n=70) | 3.2% (50.2% tok, n=63) | 19.4% (46.6% tok, n=67) | 0.0% (54.9% tok, n=62) | 3.2% (44.6% tok, n=63) | 5.3% (65.7% tok, n=133) |
| numbers written out by hand | 18.4% (28.5% tok, n=136) | 31.4% (27.8% tok, n=207) | 7.0% (61.9% tok, n=143) | 0.0% (44.0% tok, n=70) | 3.2% (51.6% tok, n=63) | 26.9% (45.5% tok, n=67) | 0.0% (55.9% tok, n=62) | 3.2% (44.2% tok, n=63) | 8.3% (60.3% tok, n=133) |
| NVIDIA NeMo Hindi rules | 8.8% (39.8% tok, n=136) | 25.1% (35.4% tok, n=207) | 20.3% (36.5% tok, n=143) | 30.0% (30.0% tok, n=70) | 6.3% (50.0% tok, n=63) | 41.8% (40.9% tok, n=67) | 3.2% (57.2% tok, n=62) | 11.1% (80.0% tok, n=63) | 30.8% (47.3% tok, n=133) |
| 1.5B LLM rewrite | 10.3% (45.1% tok, n=136) | 1.0% (80.2% tok, n=207) | 2.8% (82.6% tok, n=143) | 0.0% (59.7% tok, n=70) | 0.0% (66.2% tok, n=63) | 17.9% (64.8% tok, n=67) | 0.0% (78.3% tok, n=62) | 1.6% (53.6% tok, n=63) | 6.8% (70.6% tok, n=133) |
| 7B LLM rewrite | 4.4% (37.0% tok, n=136) | 6.8% (58.1% tok, n=207) | 13.3% (53.6% tok, n=143) | 1.4% (65.1% tok, n=70) | 4.8% (53.4% tok, n=63) | 28.4% (48.9% tok, n=67) | 1.6% (53.4% tok, n=62) | 14.3% (42.1% tok, n=63) | 13.5% (56.7% tok, n=133) |
| 7B LLM, 24 examples | 18.4% (27.9% tok, n=136) | 8.2% (49.6% tok, n=207) | 17.5% (46.8% tok, n=143) | 51.4% (20.9% tok, n=70) | 15.9% (44.6% tok, n=63) | 41.8% (39.0% tok, n=67) | 3.2% (50.9% tok, n=62) | 17.5% (35.4% tok, n=63) | 10.5% (52.0% tok, n=133) |
| stem-vaani before it saw the set | 44.7% (14.0% tok, n=47) | 59.5% (12.3% tok, n=42) | 48.8% (17.8% tok, n=41) | 71.9% (7.8% tok, n=32) | 25.0% (28.3% tok, n=32) | 48.1% (39.1% tok, n=27) | 6.5% (25.0% tok, n=31) | 41.9% (16.4% tok, n=31) | 23.4% (29.9% tok, n=47) |
| stem-vaani (rules) | 44.1% (12.0% tok, n=136) | 63.3% (11.5% tok, n=207) | 39.2% (18.2% tok, n=143) | 67.1% (8.0% tok, n=70) | 28.6% (27.2% tok, n=63) | 61.2% (22.0% tok, n=67) | 14.5% (26.1% tok, n=62) | 49.2% (13.1% tok, n=63) | 46.6% (21.1% tok, n=133) |
| reference reading (ceiling) | 44.9% (13.5% tok, n=136) | 64.7% (11.7% tok, n=207) | 38.5% (18.9% tok, n=143) | 62.9% (11.6% tok, n=70) | 30.2% (22.8% tok, n=63) | 58.2% (24.6% tok, n=67) | 14.5% (28.2% tok, n=62) | 39.7% (15.7% tok, n=63) | 45.9% (22.8% tok, n=133) | 

### By kind of line, voice pratham

| text given to the voice | line:clean | line:noisy | line:hard |
|---|---:|---:|---:|
| written line as is | 11.1% (44.4% tok, n=550) | 10.8% (44.7% tok, n=306) | 18.2% (43.1% tok, n=88) |
| numbers written out by hand | 13.8% (44.7% tok, n=550) | 12.4% (44.2% tok, n=306) | 21.6% (44.6% tok, n=88) |
| NVIDIA NeMo Hindi rules | 20.2% (43.5% tok, n=550) | 18.0% (46.7% tok, n=306) | 34.1% (41.6% tok, n=88) |
| 1.5B LLM rewrite | 3.1% (67.3% tok, n=550) | 3.9% (67.3% tok, n=306) | 14.8% (58.4% tok, n=88) |
| 7B LLM rewrite | 8.4% (51.7% tok, n=550) | 5.9% (50.9% tok, n=306) | 29.5% (43.4% tok, n=88) |
| 7B LLM, 24 examples | 16.7% (40.1% tok, n=550) | 13.7% (42.0% tok, n=306) | 38.6% (38.8% tok, n=88) |
| stem-vaani before it saw the set | 42.3% (16.9% tok, n=194) | 36.4% (22.4% tok, n=88) | 45.8% (29.4% tok, n=48) |
| stem-vaani (rules) | 47.6% (16.1% tok, n=550) | 46.7% (16.2% tok, n=306) | 56.8% (21.2% tok, n=88) |
| reference reading (ceiling) | 46.4% (17.6% tok, n=550) | 46.7% (16.6% tok, n=306) | 55.7% (21.4% tok, n=88) | 


## Before any voice: is the rewritten TEXT right?

| rewrite | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| NVIDIA NeMo Hindi rules | 63.2% (18.3% tok) | 67.9% (12.8% tok) | 55.0% (33.4% tok) | 54.0% (18.0% tok) |
| 1.5B LLM rewrite | 10.3% (56.2% tok) | 9.6% (59.9% tok) | 12.2% (49.6% tok) | 10.7% (52.5% tok) |
| 7B LLM rewrite | 16.7% (42.4% tok) | 16.9% (43.7% tok) | 17.8% (38.1% tok) | 14.7% (43.1% tok) |
| 7B LLM, 24 examples | 30.8% (29.9% tok) | 31.6% (30.9% tok) | 30.6% (27.3% tok) | 28.0% (30.0% tok) |
| 14B LLM rewrite | 21.6% (39.1% tok) | 23.0% (39.1% tok) | 21.7% (38.6% tok) | 16.0% (39.5% tok) |
| stem-vaani before it saw the set | 91.8% (2.9% tok) | – | 93.3% (2.6% tok) | 90.0% (3.1% tok) |
| stem-vaani (rules) | 99.9% (0.0% tok) | 100.0% (0.0% tok) | 99.4% (0.2% tok) | 100.0% (0.0% tok) |

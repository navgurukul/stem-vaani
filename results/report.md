
## Recogniser: mms_1b_hin  (17865 clips)

Each cell: lines whose maths the recogniser heard back whole (token error rate, number of lines).

### Voice: mms

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 0.3% (97.6% tok, n=878) | 0.4% (97.4% tok, n=569) | 0.0% (97.4% tok, n=167) | 0.7% (98.4% tok, n=142) |
| numbers written out by hand | 1.3% (86.3% tok, n=896) | 1.0% (85.9% tok, n=579) | 1.2% (85.4% tok, n=171) | 2.7% (88.7% tok, n=146) |
| stem-vaani before it saw the set | 8.2% (47.2% tok, n=329) | – | 9.5% (44.8% tok, n=179) | 6.7% (49.9% tok, n=150) |
| stem-vaani (rules) | 10.0% (47.7% tok, n=943) | 10.7% (49.0% tok, n=614) | 8.9% (43.7% tok, n=179) | 8.0% (48.1% tok, n=150) |
| reference reading (ceiling) | 9.3% (47.7% tok, n=943) | 9.6% (49.9% tok, n=614) | 8.9% (42.7% tok, n=179) | 8.7% (46.5% tok, n=150) | 

### Voice: pratham

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 3.1% (61.1% tok, n=944) | 3.4% (59.3% tok, n=614) | 3.3% (62.4% tok, n=180) | 1.3% (65.1% tok, n=150) |
| numbers written out by hand | 3.0% (61.9% tok, n=944) | 2.9% (60.1% tok, n=614) | 3.3% (62.9% tok, n=180) | 2.7% (65.9% tok, n=150) |
| NVIDIA NeMo Hindi rules | 11.7% (56.7% tok, n=944) | 14.2% (51.5% tok, n=614) | 8.3% (67.5% tok, n=180) | 5.3% (60.3% tok, n=150) |
| 1.5B LLM rewrite | 2.6% (71.1% tok, n=944) | 2.3% (71.9% tok, n=614) | 3.3% (66.9% tok, n=180) | 3.3% (73.4% tok, n=150) |
| 7B LLM rewrite | 5.6% (62.2% tok, n=944) | 6.5% (64.1% tok, n=614) | 4.4% (56.1% tok, n=180) | 3.3% (63.3% tok, n=150) |
| 7B LLM, 24 examples | 7.9% (54.5% tok, n=944) | 8.6% (55.0% tok, n=614) | 8.3% (53.7% tok, n=180) | 4.7% (54.0% tok, n=150) |
| 14B LLM rewrite | 6.8% (58.1% tok, n=944) | 6.8% (58.6% tok, n=614) | 8.3% (58.1% tok, n=180) | 4.7% (56.8% tok, n=150) |
| 14B LLM, 24 examples | 10.5% (53.2% tok, n=944) | 11.9% (53.7% tok, n=614) | 11.1% (50.9% tok, n=180) | 4.0% (54.0% tok, n=150) |
| stem-vaani before it saw the set | 15.5% (37.4% tok, n=330) | – | 17.8% (37.2% tok, n=180) | 12.7% (37.6% tok, n=150) |
| stem-vaani (rules) | 21.2% (36.7% tok, n=944) | 23.8% (37.7% tok, n=614) | 17.2% (35.2% tok, n=180) | 15.3% (35.5% tok, n=150) |
| reference reading (ceiling) | 20.8% (35.9% tok, n=944) | 22.3% (36.6% tok, n=614) | 20.0% (36.2% tok, n=180) | 15.3% (33.7% tok, n=150) | 

### Voice: priyamvada

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 3.3% (62.0% tok, n=944) | 3.9% (60.3% tok, n=614) | 1.7% (63.1% tok, n=180) | 2.7% (65.9% tok, n=150) |
| numbers written out by hand | 3.8% (62.4% tok, n=944) | 4.4% (61.2% tok, n=614) | 3.3% (62.8% tok, n=180) | 2.0% (65.3% tok, n=150) |
| stem-vaani before it saw the set | 17.6% (37.4% tok, n=330) | – | 21.7% (36.6% tok, n=180) | 12.7% (38.3% tok, n=150) |
| stem-vaani (rules) | 22.8% (36.9% tok, n=944) | 25.2% (37.4% tok, n=614) | 21.7% (35.6% tok, n=180) | 14.0% (37.1% tok, n=150) |
| reference reading (ceiling) | 21.8% (36.2% tok, n=944) | 22.5% (37.1% tok, n=614) | 23.9% (35.3% tok, n=180) | 16.7% (34.4% tok, n=150) | 

### By kind of content, voice pratham, all lines

| text given to the voice | cat:alg | cat:arith | cat:chem | cat:frac | cat:geo | cat:hard | cat:phys | cat:sent | cat:unit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| written line as is | 2.9% (50.2% tok, n=136) | 4.8% (52.3% tok, n=207) | 2.1% (74.0% tok, n=143) | 0.0% (51.5% tok, n=70) | 0.0% (60.2% tok, n=63) | 14.9% (60.2% tok, n=67) | 0.0% (67.6% tok, n=62) | 1.6% (59.9% tok, n=63) | 0.8% (83.4% tok, n=133) |
| numbers written out by hand | 0.7% (53.8% tok, n=136) | 4.8% (52.2% tok, n=207) | 1.4% (78.6% tok, n=143) | 0.0% (52.6% tok, n=70) | 1.6% (59.6% tok, n=63) | 19.4% (54.1% tok, n=67) | 0.0% (68.7% tok, n=62) | 1.6% (57.9% tok, n=63) | 0.0% (78.1% tok, n=133) |
| NVIDIA NeMo Hindi rules | 0.7% (57.3% tok, n=136) | 6.3% (52.4% tok, n=207) | 18.2% (55.4% tok, n=143) | 12.9% (41.9% tok, n=70) | 1.6% (58.0% tok, n=63) | 26.9% (47.7% tok, n=67) | 1.6% (69.9% tok, n=62) | 3.2% (67.8% tok, n=63) | 29.3% (57.9% tok, n=133) |
| 1.5B LLM rewrite | 4.4% (60.1% tok, n=136) | 1.9% (77.1% tok, n=207) | 1.4% (86.2% tok, n=143) | 0.0% (66.7% tok, n=70) | 0.0% (70.6% tok, n=63) | 13.4% (65.8% tok, n=67) | 0.0% (73.3% tok, n=62) | 0.0% (62.5% tok, n=63) | 3.0% (69.1% tok, n=133) |
| 7B LLM rewrite | 2.2% (58.2% tok, n=136) | 2.9% (68.6% tok, n=207) | 4.2% (71.1% tok, n=143) | 0.0% (67.9% tok, n=70) | 1.6% (60.8% tok, n=63) | 26.9% (51.5% tok, n=67) | 1.6% (62.4% tok, n=62) | 3.2% (50.9% tok, n=63) | 12.0% (54.7% tok, n=133) |
| 7B LLM, 24 examples | 4.4% (48.9% tok, n=136) | 3.4% (64.8% tok, n=207) | 4.2% (63.3% tok, n=143) | 18.6% (40.2% tok, n=70) | 7.9% (55.2% tok, n=63) | 26.9% (45.5% tok, n=67) | 4.8% (57.2% tok, n=62) | 4.8% (50.7% tok, n=63) | 10.5% (48.7% tok, n=133) |
| 14B LLM rewrite | 2.9% (50.0% tok, n=136) | 4.3% (60.9% tok, n=207) | 4.9% (78.4% tok, n=143) | 14.3% (36.1% tok, n=70) | 4.8% (60.0% tok, n=63) | 25.4% (47.4% tok, n=67) | 1.6% (61.0% tok, n=62) | 3.2% (51.5% tok, n=63) | 8.3% (59.1% tok, n=133) |
| 14B LLM, 24 examples | 5.9% (46.2% tok, n=136) | 4.8% (64.7% tok, n=207) | 5.6% (69.5% tok, n=143) | 22.9% (34.4% tok, n=70) | 9.5% (48.8% tok, n=63) | 26.9% (50.0% tok, n=67) | 4.8% (51.2% tok, n=62) | 4.8% (47.4% tok, n=63) | 20.3% (45.7% tok, n=133) |
| stem-vaani before it saw the set | 10.6% (29.6% tok, n=47) | 26.2% (42.2% tok, n=42) | 4.9% (53.5% tok, n=41) | 34.4% (27.2% tok, n=32) | 12.5% (32.3% tok, n=32) | 29.6% (46.4% tok, n=27) | 3.2% (35.8% tok, n=31) | 3.2% (38.7% tok, n=31) | 17.0% (34.2% tok, n=47) |
| stem-vaani (rules) | 11.0% (37.5% tok, n=136) | 26.6% (34.7% tok, n=207) | 6.3% (49.9% tok, n=143) | 40.0% (26.5% tok, n=70) | 14.3% (32.0% tok, n=63) | 35.8% (33.1% tok, n=67) | 6.5% (36.5% tok, n=62) | 9.5% (33.9% tok, n=63) | 37.6% (30.6% tok, n=133) |
| reference reading (ceiling) | 10.3% (36.9% tok, n=136) | 26.6% (34.6% tok, n=207) | 6.3% (49.4% tok, n=143) | 31.4% (23.9% tok, n=70) | 17.5% (29.2% tok, n=63) | 41.8% (28.9% tok, n=67) | 3.2% (34.5% tok, n=62) | 12.7% (34.5% tok, n=63) | 35.3% (33.0% tok, n=133) | 

### By kind of line, voice pratham

| text given to the voice | line:clean | line:noisy | line:hard |
|---|---:|---:|---:|
| written line as is | 2.4% (61.7% tok, n=550) | 1.6% (60.3% tok, n=306) | 12.5% (60.0% tok, n=88) |
| numbers written out by hand | 2.5% (62.5% tok, n=550) | 0.3% (61.7% tok, n=306) | 14.8% (57.5% tok, n=88) |
| NVIDIA NeMo Hindi rules | 10.5% (58.0% tok, n=550) | 10.1% (56.5% tok, n=306) | 23.9% (46.3% tok, n=88) |
| 1.5B LLM rewrite | 1.8% (71.9% tok, n=550) | 1.3% (71.4% tok, n=306) | 12.5% (62.0% tok, n=88) |
| 7B LLM rewrite | 3.8% (64.6% tok, n=550) | 3.6% (61.0% tok, n=306) | 23.9% (47.3% tok, n=88) |
| 7B LLM, 24 examples | 6.4% (54.1% tok, n=550) | 5.9% (57.1% tok, n=306) | 25.0% (45.3% tok, n=88) |
| 14B LLM rewrite | 5.1% (58.4% tok, n=550) | 4.6% (59.7% tok, n=306) | 25.0% (47.8% tok, n=88) |
| 14B LLM, 24 examples | 8.9% (53.4% tok, n=550) | 9.5% (54.0% tok, n=306) | 23.9% (46.6% tok, n=88) |
| stem-vaani before it saw the set | 14.4% (37.6% tok, n=194) | 13.6% (36.1% tok, n=88) | 22.9% (39.4% tok, n=48) |
| stem-vaani (rules) | 20.0% (37.3% tok, n=550) | 20.3% (36.6% tok, n=306) | 31.8% (32.2% tok, n=88) |
| reference reading (ceiling) | 18.5% (37.2% tok, n=550) | 19.6% (35.2% tok, n=306) | 38.6% (28.6% tok, n=88) | 


## Recogniser: whisper_hindi_vasista  (17865 clips)

Each cell: lines whose maths the recogniser heard back whole (token error rate, number of lines).

### Voice: mms

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 0.3% (97.8% tok, n=878) | 0.4% (97.8% tok, n=569) | 0.0% (97.4% tok, n=167) | 0.7% (98.2% tok, n=142) |
| numbers written out by hand | 2.6% (82.9% tok, n=896) | 1.9% (81.9% tok, n=579) | 2.3% (84.8% tok, n=171) | 5.5% (83.8% tok, n=146) |
| stem-vaani before it saw the set | 16.1% (51.7% tok, n=329) | – | 15.6% (52.1% tok, n=179) | 16.7% (51.3% tok, n=150) |
| stem-vaani (rules) | 18.9% (52.1% tok, n=943) | 19.2% (53.5% tok, n=614) | 17.3% (50.1% tok, n=179) | 19.3% (50.1% tok, n=150) |
| reference reading (ceiling) | 19.3% (51.5% tok, n=943) | 19.2% (53.2% tok, n=614) | 18.4% (48.2% tok, n=179) | 20.7% (50.3% tok, n=150) | 

### Voice: pratham

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 6.1% (61.7% tok, n=944) | 6.7% (60.3% tok, n=614) | 5.0% (61.9% tok, n=180) | 5.3% (65.5% tok, n=150) |
| numbers written out by hand | 6.6% (60.7% tok, n=944) | 6.8% (59.2% tok, n=614) | 6.1% (60.6% tok, n=180) | 6.0% (65.2% tok, n=150) |
| NVIDIA NeMo Hindi rules | 16.2% (56.2% tok, n=944) | 17.8% (53.6% tok, n=614) | 14.4% (60.0% tok, n=180) | 12.0% (59.7% tok, n=150) |
| 1.5B LLM rewrite | 3.2% (68.1% tok, n=944) | 2.6% (69.0% tok, n=614) | 5.6% (65.5% tok, n=180) | 2.7% (68.2% tok, n=150) |
| 7B LLM rewrite | 8.1% (58.7% tok, n=944) | 8.0% (60.3% tok, n=614) | 8.9% (54.4% tok, n=180) | 7.3% (58.9% tok, n=150) |
| 7B LLM, 24 examples | 10.7% (57.3% tok, n=944) | 11.1% (58.1% tok, n=614) | 10.6% (54.0% tok, n=180) | 9.3% (58.6% tok, n=150) |
| 14B LLM rewrite | 9.2% (56.7% tok, n=944) | 9.8% (56.8% tok, n=614) | 9.4% (54.5% tok, n=180) | 6.7% (59.0% tok, n=150) |
| 14B LLM, 24 examples | 13.3% (53.3% tok, n=944) | 15.1% (53.5% tok, n=614) | 11.1% (52.0% tok, n=180) | 8.7% (54.0% tok, n=150) |
| stem-vaani before it saw the set | 28.2% (41.3% tok, n=330) | – | 28.3% (40.6% tok, n=180) | 28.0% (42.1% tok, n=150) |
| stem-vaani (rules) | 31.8% (41.0% tok, n=944) | 31.6% (41.7% tok, n=614) | 30.6% (39.8% tok, n=180) | 34.0% (40.2% tok, n=150) |
| reference reading (ceiling) | 31.1% (40.0% tok, n=944) | 31.3% (40.2% tok, n=614) | 30.6% (39.1% tok, n=180) | 31.3% (40.5% tok, n=150) | 

### Voice: priyamvada

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 4.6% (62.1% tok, n=944) | 4.9% (61.1% tok, n=614) | 3.9% (61.4% tok, n=180) | 4.0% (65.9% tok, n=150) |
| numbers written out by hand | 5.5% (63.5% tok, n=944) | 5.9% (62.1% tok, n=614) | 5.0% (62.5% tok, n=180) | 4.7% (68.8% tok, n=150) |
| stem-vaani before it saw the set | 20.3% (43.4% tok, n=330) | – | 20.6% (42.9% tok, n=180) | 20.0% (44.0% tok, n=150) |
| stem-vaani (rules) | 24.2% (42.5% tok, n=944) | 25.1% (42.8% tok, n=614) | 21.1% (41.6% tok, n=180) | 24.0% (42.5% tok, n=150) |
| reference reading (ceiling) | 23.0% (43.5% tok, n=944) | 23.9% (43.6% tok, n=614) | 21.1% (44.0% tok, n=180) | 21.3% (42.3% tok, n=150) | 

### By kind of content, voice pratham, all lines

| text given to the voice | cat:alg | cat:arith | cat:chem | cat:frac | cat:geo | cat:hard | cat:phys | cat:sent | cat:unit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| written line as is | 2.9% (54.2% tok, n=136) | 11.1% (54.0% tok, n=207) | 4.2% (75.0% tok, n=143) | 1.4% (57.9% tok, n=70) | 1.6% (60.0% tok, n=63) | 28.4% (55.6% tok, n=67) | 0.0% (69.7% tok, n=62) | 3.2% (56.2% tok, n=63) | 1.5% (73.2% tok, n=133) |
| numbers written out by hand | 3.7% (52.3% tok, n=136) | 13.5% (49.1% tok, n=207) | 4.9% (76.9% tok, n=143) | 1.4% (55.3% tok, n=70) | 1.6% (62.0% tok, n=63) | 25.4% (51.9% tok, n=67) | 0.0% (70.2% tok, n=62) | 3.2% (55.6% tok, n=63) | 0.8% (73.4% tok, n=133) |
| NVIDIA NeMo Hindi rules | 0.7% (53.0% tok, n=136) | 10.6% (56.7% tok, n=207) | 16.1% (61.2% tok, n=143) | 2.9% (69.0% tok, n=70) | 4.8% (55.0% tok, n=63) | 38.8% (37.6% tok, n=67) | 0.0% (68.3% tok, n=62) | 11.1% (56.0% tok, n=63) | 51.9% (38.1% tok, n=133) |
| 1.5B LLM rewrite | 2.9% (52.1% tok, n=136) | 1.4% (75.2% tok, n=207) | 0.7% (90.8% tok, n=143) | 2.9% (63.5% tok, n=70) | 0.0% (67.0% tok, n=63) | 14.9% (62.8% tok, n=67) | 0.0% (68.5% tok, n=62) | 3.2% (61.2% tok, n=63) | 6.0% (60.6% tok, n=133) |
| 7B LLM rewrite | 1.5% (53.7% tok, n=136) | 3.9% (62.7% tok, n=207) | 2.1% (74.8% tok, n=143) | 1.4% (65.4% tok, n=70) | 3.2% (58.4% tok, n=63) | 25.4% (54.1% tok, n=67) | 6.5% (55.5% tok, n=62) | 4.8% (47.8% tok, n=63) | 27.1% (40.6% tok, n=133) |
| 7B LLM, 24 examples | 2.9% (50.8% tok, n=136) | 2.4% (64.2% tok, n=207) | 5.6% (77.1% tok, n=143) | 21.4% (65.8% tok, n=70) | 9.5% (55.6% tok, n=63) | 34.3% (42.9% tok, n=67) | 1.6% (51.2% tok, n=62) | 9.5% (50.6% tok, n=63) | 24.8% (32.6% tok, n=133) |
| 14B LLM rewrite | 7.4% (47.0% tok, n=136) | 4.3% (59.5% tok, n=207) | 4.2% (80.9% tok, n=143) | 10.0% (62.6% tok, n=70) | 4.8% (53.8% tok, n=63) | 26.9% (49.2% tok, n=67) | 1.6% (57.2% tok, n=62) | 4.8% (44.2% tok, n=63) | 22.6% (38.3% tok, n=133) |
| 14B LLM, 24 examples | 5.9% (46.1% tok, n=136) | 4.8% (60.1% tok, n=207) | 5.6% (75.8% tok, n=143) | 25.7% (62.0% tok, n=70) | 7.9% (47.2% tok, n=63) | 31.3% (44.0% tok, n=67) | 4.8% (44.0% tok, n=62) | 9.5% (45.7% tok, n=63) | 35.3% (31.1% tok, n=133) |
| stem-vaani before it saw the set | 4.3% (34.8% tok, n=47) | 28.6% (38.7% tok, n=42) | 7.3% (72.1% tok, n=41) | 21.9% (61.2% tok, n=32) | 18.8% (39.4% tok, n=32) | 51.9% (35.7% tok, n=27) | 12.9% (35.8% tok, n=31) | 32.3% (34.0% tok, n=31) | 74.5% (9.4% tok, n=47) |
| stem-vaani (rules) | 4.4% (41.6% tok, n=136) | 25.6% (40.4% tok, n=207) | 14.7% (63.5% tok, n=143) | 35.7% (58.8% tok, n=70) | 17.5% (36.4% tok, n=63) | 56.7% (25.2% tok, n=67) | 19.4% (33.6% tok, n=62) | 34.9% (32.6% tok, n=63) | 84.2% (5.3% tok, n=133) |
| reference reading (ceiling) | 5.9% (40.0% tok, n=136) | 25.6% (38.6% tok, n=207) | 14.7% (62.9% tok, n=143) | 25.7% (54.5% tok, n=70) | 17.5% (36.0% tok, n=63) | 58.2% (25.6% tok, n=67) | 16.1% (34.2% tok, n=62) | 31.7% (33.9% tok, n=63) | 85.7% (4.9% tok, n=133) | 

### By kind of line, voice pratham

| text given to the voice | line:clean | line:noisy | line:hard |
|---|---:|---:|---:|
| written line as is | 4.7% (62.9% tok, n=550) | 3.3% (61.2% tok, n=306) | 25.0% (53.7% tok, n=88) |
| numbers written out by hand | 5.6% (61.0% tok, n=550) | 4.2% (62.0% tok, n=306) | 20.5% (51.6% tok, n=88) |
| NVIDIA NeMo Hindi rules | 15.8% (58.3% tok, n=550) | 11.8% (56.0% tok, n=306) | 34.1% (38.0% tok, n=88) |
| 1.5B LLM rewrite | 2.4% (68.3% tok, n=550) | 1.6% (69.7% tok, n=306) | 13.6% (58.2% tok, n=88) |
| 7B LLM rewrite | 6.7% (57.8% tok, n=550) | 5.2% (61.4% tok, n=306) | 26.1% (52.9% tok, n=88) |
| 7B LLM, 24 examples | 8.4% (57.5% tok, n=550) | 8.8% (59.7% tok, n=306) | 31.8% (43.5% tok, n=88) |
| 14B LLM rewrite | 7.6% (57.7% tok, n=550) | 7.2% (57.2% tok, n=306) | 26.1% (46.1% tok, n=88) |
| 14B LLM, 24 examples | 11.3% (54.5% tok, n=550) | 12.4% (53.4% tok, n=306) | 29.5% (42.0% tok, n=88) |
| stem-vaani before it saw the set | 28.9% (40.6% tok, n=194) | 17.0% (44.9% tok, n=88) | 45.8% (34.9% tok, n=48) |
| stem-vaani (rules) | 30.4% (41.9% tok, n=550) | 28.4% (42.0% tok, n=306) | 52.3% (27.8% tok, n=88) |
| reference reading (ceiling) | 29.5% (41.0% tok, n=550) | 28.1% (41.0% tok, n=306) | 52.3% (27.1% tok, n=88) | 


## Recogniser: whisper_large_v3  (17865 clips)

Each cell: lines whose maths the recogniser heard back whole (token error rate, number of lines).

### Voice: mms

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 0.3% (98.1% tok, n=878) | 0.4% (98.3% tok, n=569) | 0.0% (97.4% tok, n=167) | 0.7% (98.2% tok, n=142) |
| numbers written out by hand | 3.0% (85.4% tok, n=896) | 3.5% (86.3% tok, n=579) | 1.2% (83.1% tok, n=171) | 3.4% (85.2% tok, n=146) |
| stem-vaani before it saw the set | 18.5% (34.6% tok, n=329) | – | 20.1% (33.2% tok, n=179) | 16.7% (36.1% tok, n=150) |
| stem-vaani (rules) | 22.7% (34.5% tok, n=943) | 24.4% (35.0% tok, n=614) | 20.1% (32.4% tok, n=179) | 18.7% (35.0% tok, n=150) |
| reference reading (ceiling) | 23.3% (34.3% tok, n=943) | 24.6% (35.4% tok, n=614) | 20.7% (32.4% tok, n=179) | 21.3% (33.3% tok, n=150) | 

### Voice: pratham

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 12.3% (42.8% tok, n=944) | 14.8% (40.4% tok, n=614) | 10.0% (43.1% tok, n=180) | 4.7% (49.4% tok, n=150) |
| numbers written out by hand | 15.1% (43.2% tok, n=944) | 18.6% (40.5% tok, n=614) | 10.0% (45.8% tok, n=180) | 7.3% (48.3% tok, n=150) |
| NVIDIA NeMo Hindi rules | 26.5% (41.2% tok, n=944) | 30.9% (34.3% tok, n=614) | 18.9% (55.4% tok, n=180) | 17.3% (45.8% tok, n=150) |
| 1.5B LLM rewrite | 5.2% (63.5% tok, n=944) | 5.2% (65.0% tok, n=614) | 7.2% (59.3% tok, n=180) | 2.7% (63.7% tok, n=150) |
| 7B LLM rewrite | 13.2% (46.6% tok, n=944) | 13.5% (47.6% tok, n=614) | 13.9% (41.3% tok, n=180) | 11.3% (49.8% tok, n=150) |
| 7B LLM, 24 examples | 22.4% (35.9% tok, n=944) | 23.1% (36.7% tok, n=614) | 20.6% (34.6% tok, n=180) | 21.3% (35.2% tok, n=150) |
| 14B LLM rewrite | 16.7% (45.1% tok, n=944) | 17.9% (43.5% tok, n=614) | 16.7% (43.6% tok, n=180) | 12.0% (51.5% tok, n=150) |
| 14B LLM, 24 examples | 25.7% (33.1% tok, n=944) | 28.2% (33.0% tok, n=614) | 24.4% (32.1% tok, n=180) | 17.3% (34.5% tok, n=150) |
| stem-vaani before it saw the set | 56.4% (13.1% tok, n=330) | – | 53.9% (13.8% tok, n=180) | 59.3% (12.3% tok, n=150) |
| stem-vaani (rules) | 62.9% (10.7% tok, n=944) | 65.1% (10.4% tok, n=614) | 55.6% (12.6% tok, n=180) | 62.7% (9.6% tok, n=150) |
| reference reading (ceiling) | 62.5% (11.5% tok, n=944) | 63.8% (11.9% tok, n=614) | 56.7% (12.4% tok, n=180) | 64.0% (9.2% tok, n=150) | 

### Voice: priyamvada

| text given to the voice | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| written line as is | 14.5% (44.2% tok, n=944) | 16.6% (43.6% tok, n=614) | 13.3% (43.4% tok, n=180) | 7.3% (46.8% tok, n=150) |
| numbers written out by hand | 16.0% (43.1% tok, n=944) | 18.7% (40.9% tok, n=614) | 13.3% (43.3% tok, n=180) | 8.0% (49.4% tok, n=150) |
| stem-vaani before it saw the set | 55.8% (15.2% tok, n=330) | – | 57.8% (14.6% tok, n=180) | 53.3% (15.9% tok, n=150) |
| stem-vaani (rules) | 61.3% (12.0% tok, n=944) | 62.9% (12.2% tok, n=614) | 58.3% (12.0% tok, n=180) | 58.7% (11.6% tok, n=150) |
| reference reading (ceiling) | 58.2% (15.2% tok, n=944) | 59.3% (17.3% tok, n=614) | 57.2% (13.0% tok, n=180) | 54.7% (11.6% tok, n=150) | 

### By kind of content, voice pratham, all lines

| text given to the voice | cat:alg | cat:arith | cat:chem | cat:frac | cat:geo | cat:hard | cat:phys | cat:sent | cat:unit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| written line as is | 22.1% (25.9% tok, n=136) | 22.2% (30.9% tok, n=207) | 10.5% (54.8% tok, n=143) | 1.4% (43.2% tok, n=70) | 3.2% (49.0% tok, n=63) | 19.4% (46.6% tok, n=67) | 0.0% (52.8% tok, n=62) | 3.2% (43.3% tok, n=63) | 5.3% (62.1% tok, n=133) |
| numbers written out by hand | 19.1% (27.1% tok, n=136) | 33.3% (27.1% tok, n=207) | 7.7% (61.5% tok, n=143) | 0.0% (42.3% tok, n=70) | 4.8% (48.6% tok, n=63) | 26.9% (44.7% tok, n=67) | 0.0% (53.9% tok, n=62) | 4.8% (42.5% tok, n=63) | 9.8% (58.7% tok, n=133) |
| NVIDIA NeMo Hindi rules | 8.8% (36.9% tok, n=136) | 28.5% (34.1% tok, n=207) | 25.9% (33.3% tok, n=143) | 34.3% (29.3% tok, n=70) | 9.5% (45.8% tok, n=63) | 43.3% (39.1% tok, n=67) | 3.2% (56.4% tok, n=62) | 17.5% (74.3% tok, n=63) | 52.6% (36.6% tok, n=133) |
| 1.5B LLM rewrite | 11.8% (37.9% tok, n=136) | 1.0% (80.5% tok, n=207) | 2.8% (82.3% tok, n=143) | 0.0% (58.8% tok, n=70) | 0.0% (63.2% tok, n=63) | 17.9% (62.4% tok, n=67) | 0.0% (71.8% tok, n=62) | 3.2% (50.9% tok, n=63) | 9.8% (63.6% tok, n=133) |
| 7B LLM rewrite | 11.8% (30.8% tok, n=136) | 7.7% (55.9% tok, n=207) | 13.3% (52.1% tok, n=143) | 1.4% (63.2% tok, n=70) | 4.8% (48.0% tok, n=63) | 32.8% (47.7% tok, n=67) | 11.3% (48.4% tok, n=62) | 15.9% (38.2% tok, n=63) | 23.3% (45.1% tok, n=133) |
| 7B LLM, 24 examples | 22.8% (22.7% tok, n=136) | 11.1% (47.3% tok, n=207) | 18.9% (44.2% tok, n=143) | 57.1% (20.3% tok, n=70) | 15.9% (42.2% tok, n=63) | 41.8% (38.0% tok, n=67) | 8.1% (39.7% tok, n=62) | 19.0% (31.5% tok, n=63) | 26.3% (37.0% tok, n=133) |
| 14B LLM rewrite | 22.8% (29.3% tok, n=136) | 11.6% (51.4% tok, n=207) | 7.7% (65.5% tok, n=143) | 32.9% (31.4% tok, n=70) | 12.7% (45.8% tok, n=63) | 38.8% (44.7% tok, n=67) | 3.2% (50.7% tok, n=62) | 15.9% (36.5% tok, n=63) | 17.3% (44.5% tok, n=133) |
| 14B LLM, 24 examples | 33.8% (17.1% tok, n=136) | 15.9% (44.3% tok, n=207) | 13.3% (47.8% tok, n=143) | 45.7% (24.4% tok, n=70) | 25.4% (28.0% tok, n=63) | 44.8% (38.7% tok, n=67) | 9.7% (36.3% tok, n=62) | 19.0% (30.9% tok, n=63) | 36.8% (29.1% tok, n=133) |
| stem-vaani before it saw the set | 57.4% (9.7% tok, n=47) | 71.4% (8.3% tok, n=42) | 48.8% (17.0% tok, n=41) | 81.2% (4.4% tok, n=32) | 37.5% (12.8% tok, n=32) | 55.6% (36.6% tok, n=27) | 19.4% (19.6% tok, n=31) | 51.6% (9.7% tok, n=31) | 72.3% (9.9% tok, n=47) |
| stem-vaani (rules) | 63.2% (7.4% tok, n=136) | 74.9% (7.4% tok, n=207) | 42.0% (16.0% tok, n=143) | 78.6% (5.1% tok, n=70) | 41.3% (13.0% tok, n=63) | 68.7% (19.9% tok, n=67) | 29.0% (19.4% tok, n=62) | 65.1% (7.5% tok, n=63) | 80.5% (6.6% tok, n=133) |
| reference reading (ceiling) | 64.0% (7.6% tok, n=136) | 75.4% (8.7% tok, n=207) | 41.3% (16.2% tok, n=143) | 72.9% (9.0% tok, n=70) | 49.2% (11.2% tok, n=63) | 68.7% (20.7% tok, n=67) | 29.0% (19.2% tok, n=62) | 57.1% (9.2% tok, n=63) | 79.7% (7.9% tok, n=133) | 

### By kind of line, voice pratham

| text given to the voice | line:clean | line:noisy | line:hard |
|---|---:|---:|---:|
| written line as is | 12.2% (42.7% tok, n=550) | 10.8% (42.9% tok, n=306) | 18.2% (42.5% tok, n=88) |
| numbers written out by hand | 14.9% (43.6% tok, n=550) | 13.7% (42.4% tok, n=306) | 21.6% (43.8% tok, n=88) |
| NVIDIA NeMo Hindi rules | 26.4% (40.3% tok, n=550) | 24.2% (42.9% tok, n=306) | 35.2% (40.5% tok, n=88) |
| 1.5B LLM rewrite | 3.8% (64.4% tok, n=550) | 4.6% (63.0% tok, n=306) | 15.9% (57.0% tok, n=88) |
| 7B LLM rewrite | 12.2% (47.5% tok, n=550) | 9.2% (46.2% tok, n=306) | 34.1% (41.0% tok, n=88) |
| 7B LLM, 24 examples | 21.8% (35.1% tok, n=550) | 18.3% (37.0% tok, n=306) | 39.8% (38.0% tok, n=88) |
| 14B LLM rewrite | 16.0% (46.4% tok, n=550) | 12.4% (43.2% tok, n=306) | 36.4% (42.5% tok, n=88) |
| 14B LLM, 24 examples | 24.9% (32.6% tok, n=550) | 22.9% (33.6% tok, n=306) | 40.9% (35.4% tok, n=88) |
| stem-vaani before it saw the set | 58.8% (10.4% tok, n=194) | 52.3% (14.3% tok, n=88) | 54.2% (26.1% tok, n=48) |
| stem-vaani (rules) | 63.1% (10.3% tok, n=550) | 62.4% (9.9% tok, n=306) | 63.6% (19.2% tok, n=88) |
| reference reading (ceiling) | 61.6% (11.6% tok, n=550) | 63.4% (9.9% tok, n=306) | 64.8% (18.0% tok, n=88) | 


## Before any voice: is the rewritten TEXT right?

| rewrite | all | tuned set | blind set 1 | blind set 2 |
|---|---:|---:|---:|---:|
| NVIDIA NeMo Hindi rules | 64.3% (18.0% tok) | 68.7% (12.5% tok) | 56.7% (32.8% tok) | 55.3% (17.7% tok) |
| 1.5B LLM rewrite | 10.2% (56.1% tok) | 9.6% (59.8% tok) | 11.7% (49.6% tok) | 10.7% (52.6% tok) |
| 7B LLM rewrite | 17.7% (40.8% tok) | 18.4% (42.2% tok) | 17.8% (36.4% tok) | 14.7% (41.5% tok) |
| 7B LLM, 24 examples | 30.9% (28.9% tok) | 31.9% (30.0% tok) | 30.0% (26.0% tok) | 28.0% (29.0% tok) |
| 14B LLM rewrite | 22.5% (37.5% tok) | 23.9% (37.6% tok) | 21.7% (37.0% tok) | 17.3% (37.7% tok) |
| 14B LLM, 24 examples | 36.2% (26.3% tok) | 37.9% (27.3% tok) | 34.4% (23.6% tok) | 31.3% (26.5% tok) |
| stem-vaani before it saw the set | 92.1% (2.7% tok) | – | 93.9% (2.3% tok) | 90.0% (3.1% tok) |
| stem-vaani (rules) | 100.0% (0.0% tok) | 100.0% (0.0% tok) | 100.0% (0.0% tok) | 100.0% (0.0% tok) |

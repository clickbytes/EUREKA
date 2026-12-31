# R616 · Segmented regression record

31 December 2026 UTC. [Run 001, versions, failures and limitations](RUN-001.md). This records the successful checks assembled from several invocations during the integrated restart. Each R identifier below reports one successful exit. Test coverage and optional skips are inherited from the pinned test scripts. Repeated identifiers reflect the registered list and do not count as separate studies.

## B02 standalone

~~~text
PASS declared ancestry and premise differences
PASS dimensions, guarded equivalence, limits, numerical checks and witnesses
PASS scoring, validation and generated board
PASS five frozen advisory packets
P001/D01 anchor found 04680c8c23ed664c83dd51f4ec4219f6e90e0322 docs/dispersion-control.md 9
P001/F03 anchor found 04680c8c23ed664c83dd51f4ec4219f6e90e0322 docs/dispersion-control.md 13
P022/F04 anchor found 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1 proofs/D1-068.md 13
P018/F03 anchor found 27f8d868ed16cc121bd908dd641cb5859611d6a4 docs/moving-calorimeter.md 11
~~~

## Analytical workflow and initial sequence

The command was `python3 -B -u tools/check.py --analytical --pins` with the environment in the run record. This initial invocation then stopped at R274 because a historical Git object was missing.

~~~text
PASS newton
PASS root
PASS norm
PASS offset
PASS log
PASS series
PASS atlas coverage
PASS premise ledger
PASS translation cards
B05 sources: 8 exact anchors; statuses={'available': 3, 'unavailable': 5}; bounded untrusted discovery PASS
PASS A01-A12 queue order, first-pass registry links, exact pinned labs and separate lab identities
PASS OP01-OP16, L0-L10 and eleven role mappings
PASS independent P018 receiver identity, SI dimensions, P022 zero-share root and limit/invalid branch
PASS check_trace_contract
PASS check_homogeneous_differentials
PASS check_conditional_inverse_and_source_match
PASS check_distinct_p022_p071_norm
PASS check_branch_diagnostics_and_loss
PASS B05 clock trace: source conditions retained, exact identities, distinct P022/P071 model, branches, negative control, and conditioning
PASS exact inverse, omission, sensitivities, scaling witnesses, inconsistent equations and status
PASS policy, dimensions, parameter atlas, factor search, replay, premise inheritance and review gate
PASS analytical workflow (legacy scripts skipped)
~~~

### Successful initial R calls (99)

~~~text
R127 R131 R128 R129 R130 R135 R136 R132 R133 R134 R137 R138
R139 R140 R141 R146 R147 R148 R149 R150 R151 R160 R161 R162
R164 R165 R166 R167 R190 R191 R192 R193 R194 R195 R196 R197
R198 R199 R200 R212 R213 R214 R217 R218 R219 R220 R221 R222
R223 R224 R225 R226 R227 R228 R229 R230 R231 R232 R233 R234
R235 R236 R237 R238 R239 R240 R241 R242 R243 R244 R245 R246
R247 R248 R249 R250 R251 R252 R253 R254 R255 R256 R258 R259
R260 R261 R257 R262 R263 R264 R265 R266 R267 R268 R269 R270
R271 R272 R273
~~~

## Supplemental runs

Each entry here used `python3 -B experiments/Rxxx/check.py` from the repository root, replacing Rxxx by the indicated number. After fetching historical objects, a scratch helper read the sequence from the scripts and analytical lists in tools/check.py. It split the suffix starting at R274 by numeric ID below or above 297, with 297 included in the second part. The latter was restarted at R347 when Git archive attempted a large fetch. The sequence below records successful exits only, without double counting that restart or the separate patch reruns.

### First part (68)

~~~text
R274 R275 R276 R277 R278 R279 R280 R281 R282 R283 R284 R285
R286 R287 R288 R289 R290 R291 R292 R293 R294 R295 R142 R143
R144 R145 R152 R153 R154 R155 R156 R157 R158 R159 R163 R168
R169 R170 R171 R172 R173 R174 R175 R176 R177 R178 R179 R180
R181 R182 R183 R184 R185 R186 R187 R188 R189 R201 R202 R203
R204 R205 R206 R207 R208 R209 R210 R215
~~~

### Second part before R347 (62)

~~~text
R334 R335 R336 R338 R339 R344 R534 R579 R607 R609 R610 R611
R298 R299 R300 R301 R302 R303 R304 R305 R306 R307 R308 R309
R310 R311 R312 R313 R314 R297 R315 R316 R317 R318 R319 R320
R321 R322 R323 R324 R325 R326 R327 R328 R329 R330 R331 R332
R333 R334 R335 R336 R337 R338 R339 R340 R341 R342 R343 R344
R345 R346
~~~

### R347 and later in registered order (217)

~~~text
R347 R348 R349 R350 R351 R352 R353 R354 R355 R356 R357 R358
R359 R360 R361 R362 R363 R364 R365 R366 R367 R368 R369 R370
R371 R372 R373 R374 R375 R376 R377 R378 R379 R380 R381 R382
R383 R384 R385 R386 R387 R388 R389 R390 R391 R392 R393 R394
R395 R396 R397 R398 R399 R400 R401 R402 R403 R404 R405 R406
R407 R408 R409 R410 R411 R412 R413 R414 R415 R416 R417 R418
R419 R420 R421 R422 R423 R424 R425 R426 R427 R432 R433 R434
R435 R437 R438 R440 R441 R442 R443 R444 R445 R448 R449 R451
R452 R453 R454 R456 R458 R459 R460 R462 R463 R464 R467 R468
R469 R470 R471 R473 R474 R476 R478 R479 R481 R482 R483 R484
R486 R487 R488 R489 R490 R491 R492 R495 R496 R497 R498 R499
R500 R503 R505 R506 R507 R508 R509 R510 R511 R512 R513 R514
R515 R516 R518 R519 R520 R521 R522 R523 R524 R529 R530 R531
R532 R549 R550 R551 R552 R553 R554 R555 R556 R557 R558 R559
R560 R561 R562 R563 R564 R565 R566 R567 R568 R569 R570 R571
R572 R573 R574 R575 R576 R577 R578 R580 R581 R582 R583 R584
R585 R586 R588 R589 R590 R591 R592 R593 R594 R595 R596 R597
R598 R599 R600 R601 R602 R603 R604 R605 R606 R607 R612 R614
R615
~~~

## Coverage cross-check

Reconstructed the expected calls by filtering the script map by both the paper checks and the analytical set, then appending the separate study loop. The multiset of successful calls matched exactly, including all repeated IDs.

~~~text
PASS 446 calls, 439 distinct R identifiers, 0 missing and 0 extra
Repeated IDs: R334 R335 R336 R338 R339 R344 R607
PASS atlas/README.md compared to render(read_papers(root))
PASS 12 Git links from docs/pins.json compared to git ls-tree HEAD
PASS 35 archived files compared by git hash-object to the pinned STO tree
~~~

# R114 formula graph

```mermaid
flowchart TD
  P46A[P046/F01 dual inversion] --> F01[P067/F01 exact share ambiguity]
  P46B[P046/F03 curvature calibration] --> F01
  P001[P001/F02 and F03 development controls] --> F02[P067/F02 one-point response control]
  F01 --> F02
  F01 --> F03[P067/F03 slope and momentum error]
  F03 --> F04[P067/F04 covered-slope energy]
  P022[P022/F03 and F04 conditional share context] --> F05[P067/F05 species gauge]
  F01 --> F05
```

F02's root/logcosh example matches a scalar response at the same normalized momentum; its local speeds differ. It is not a collision in the full speed-indexed curve. F01 and F05 establish the full-curve ambiguity.

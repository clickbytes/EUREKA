# R112 · Two-channel spectral inverse and stability

Continue P051 selective radiation, P059 stability as a parallel analogy. P065 reserved. Collinear opposing beams, calibrated sharp rest-frequency threshold and rapidity eta, independent lab energy spectral measures positive frequencies, fixed total energies. Read pinned SIRA N13/MATTER and STO calibration context. Work in dimensionless frequency relative to threshold, E units. 8 min, exact and numerical tolerance 1e-10.
~~~mermaid
flowchart TD
 A["P051 F04 combined signed scan"] --> T1["Signed and unsigned channels"]
 T1 --> T2["Tail inversion on frequency window"]
 T2 --> T3["Noise conditioning and optimal rapidity"]
 T2 --> T4["Finite-threshold null witness"]
 T3 --> T5["Band and smooth spectral targets"]
 T4 --> T5
~~~
T01 combine signed force and absorbed energy flux (normalize units) for two collinear beams; derive two-channel inverse. T02 exact tail maps, endpoints and finite rapidity coverage. T03 error amplification, asymmetric Doppler factors, choice of threshold/rest-frame eta. T04 construct equal finite threshold readings plus same total/count if possible with distinct spectra, and explicit separation. T05 recover spectral band or smooth acceptance via tail data; give noise/interpolation bound with density or regularity stated, compare angle inverse. No general joint-spectrum reconstruction claim. Full proof/check/registry, rendered paper if verified.

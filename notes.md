Ideas:
- predict quality flags (one for each band)
- detect supernovae
- detect AGNs

Parquets are detected objects including:
- positions
- magnitudes
- astrometric uncertainties
- photometric uncertainties
- flags
 - reliability
 - quality
- associations with 2MASS catalog
- apparent motion

| name          | type     | description      |
|---------------|----------|------------------|
| designation   | object   | name             |
| ra            | float64  | Right ascension  |
| dec           | float64  | Declination      |
| sigra         | float64  | 1-sig uncty RA   |
| sigdec        | float64  | 1-sig uncty DEC  |
| sigradec      | float64  | co-sig DEC & RA  |
| glon          | float64  | Galactic longitude |
| glat          | float64  | Galactic latitude |
| elon          | float64  | Ecliptic longitude |
| elat          | float64  | Ecliptic latitude |
| wx            | float64  | x-pixel coord on image |
| wy            | float64  | y-pixel coord on image |
| cntr          | int64    | catalog/reject id |
| source_id     | object   | UID |
| coadd_id      | object   | Tile ID |
| src           | int64    | Seq ID in Tile |

Primary Photometry
| name | Type | Description |
|---------------|----------|--------------|
| w1mpro        | float64  | W1 Mag |
| w1sigmpro     | float64  | W1 Mag uncty |
| w1snr         | float64  | W1 SNR |
| w1rchi2       | float64  | W1 chi^2 |
| w2mpro        | float64  | W2 Mag |
| w2sigmpro     | float64  | W2 Mag uncty |
| w2snr         | float64  | W2 SNR |
| w2rchi2       | float64  | W2 chi^2 |
| w3mpro        | float64  | W3 Mag |
| w3sigmpro     | float64  | W3 Mag uncty |
| w3snr         | float64  | W3 SNR |
| w3rchi2       | float64  | W3 chi^2 |
| w4mpro        | float64  | W4 Mag |
| w4sigmpro     | float64  | W4 Mag uncty |
| w4snr         | float64  | W4 SNR |
| w4rchi2       | float64  | W4 chi^2 |
| rchi2         | float64  | Comb chi^2 |
| nb            | int64    | # of components used in fitting |
| na            | int64    | flag - active deblending |
| w1sat         | float64  | Saturated pixel frac |
| w2sat         | float64  | Saturated pixel frac |
| w3sat         | float64  | Saturated pixel frac |
| w4sat         | float64  | Saturated pixel frac |
| satnum        | object   | |

Motion fit params

| ra_pm         | float64  |
| dec_pm        | float64  |
| sigra_pm      | float64  |
| sigdec_pm     | float64  |
| sigradec_pm   | float64  |
| pmra          | float64  |
| sigpmra       | float64  |
| pmdec         | float64  |
| sigpmdec      | float64  |
| w1rchi2_pm    | float64  |
| w2rchi2_pm    | float64  |
| w3rchi2_pm    | float64  |
| w4rchi2_pm    | float64  |
| rchi2_pm      | float64  |
| pmcode        | object   |
| cc_flags      | object   |
| rel           | object   |
| ext_flg       | int64    |
| var_flg       | object   |
| ph_qual       | object   |
| det_bit       | int64    |
| moon_lev      | object   |
| w1nm          | float64  |
| w1m           | float64  |
| w2nm          | float64  |
| w2m           | float64  |
| w3nm          | float64  |
| w3m           | float64  |
| w4nm          | float64  |
| w4m           | float64  |
| w1cov         | float64  |
| w2cov         | float64  |
| w3cov         | float64  |
| w4cov         | float64  |
| w1cc_map      | int64    | bitmap: S	0	0	0	O	H	0	P	D
| w1cc_map_str  | object   |
| w2cc_map      | int64    |
| w2cc_map_str  | object   |
| w3cc_map      | int64    |
| w3cc_map_str  | object   |
| w4cc_map      | int64    |
| w4cc_map_str  | object   |
| best_use_cntr | int64    |
| ngrp          | int64    |
| w1flux        | float64  |
| w1sigflux     | float64  |
| w1sky         | float64  |
| w1sigsk       | float64  |
| w1conf        | float64  |
| w2flux        | float64  |
| w2sigflux     | float64  |
| w2sky         | float64  |
| w2sigsk       | float64  |
| w2conf        | float64  |
| w3flux        | float64  |
| w3sigflux     | float64  |
| w3sky         | float64  |
| w3sigsk       | float64  |
| w3conf        | float64  |
| w4flux        | float64  |
| w4sigflux     | float64  |
| w4sky         | float64  |
| w4sigsk       | float64  |
| w4conf        | float64  |
| w1mag         | float64  |
| w1sigm        | float64  |
| w1flg         | float64  |
| w1mcor        | float64  |
| w2mag         | float64  |
| w2sigm        | float64  |
| w2flg         | float64  |
| w2mcor        | float64  |
| w3mag         | float64  |
| w3sigm        | float64  |
| w3flg         | float64  |
| w3mcor        | float64  |
| w4mag         | float64  |
| w4sigm        | float64  |
| w4flg         | float64  |
| w4mcor        | float64  |
| w1mag_1       | float64  |
| w1sigm_1      | float64  |
| w1flg_1       | float64  |
| w2mag_1       | float64  |
| w2sigm_1      | float64  |
| w2flg_1       | float64  |
| w3mag_1       | float64  |
| w3sigm_1      | float64  |
| w3flg_1       | float64  |
| w4mag_1       | float64  |
| w4sigm_1      | float64  |
| w4flg_1       | float64  |
| w1mag_2       | float64  |
| w1sigm_2      | float64  |
| w1flg_2       | float64  |
| w2mag_2       | float64  |
| w2sigm_2      | float64  |
| w2flg_2       | float64  |
| w3mag_2       | float64  |
| w3sigm_2      | float64  |
| w3flg_2       | float64  |
| w4mag_2       | float64  |
| w4sigm_2      | float64  |
| w4flg_2       | float64  |
| w1mag_3       | float64  |
| w1sigm_3      | float64  |
| w1flg_3       | float64  |
| w2mag_3       | float64  |
| w2sigm_3      | float64  |
| w2flg_3       | float64  |
| w3mag_3       | float64  |
| w3sigm_3      | float64  |
| w3flg_3       | float64  |
| w4mag_3       | float64  |
| w4sigm_3      | float64  |
| w4flg_3       | float64  |
| w1mag_4       | float64  |
| w1sigm_4      | float64  |
| w1flg_4       | float64  |
| w2mag_4       | float64  |
| w2sigm_4      | float64  |
| w2flg_4       | float64  |
| w3mag_4       | float64  |
| w3sigm_4      | float64  |
| w3flg_4       | float64  |
| w4mag_4       | float64  |
| w4sigm_4      | float64  |
| w4flg_4       | float64  |
| w1mag_5       | float64  |
| w1sigm_5      | float64  |
| w1flg_5       | float64  |
| w2mag_5       | float64  |
| w2sigm_5      | float64  |
| w2flg_5       | float64  |
| w3mag_5       | float64  |
| w3sigm_5      | float64  |
| w3flg_5       | float64  |
| w4mag_5       | float64  |
| w4sigm_5      | float64  |
| w4flg_5       | float64  |
| w1mag_6       | float64  |
| w1sigm_6      | float64  |
| w1flg_6       | float64  |
| w2mag_6       | float64  |
| w2sigm_6      | float64  |
| w2flg_6       | float64  |
| w3mag_6       | float64  |
| w3sigm_6      | float64  |
| w3flg_6       | float64  |
| w4mag_6       | float64  |
| w4sigm_6      | float64  |
| w4flg_6       | float64  |
| w1mag_7       | float64  |
| w1sigm_7      | float64  |
| w1flg_7       | float64  |
| w2mag_7       | float64  |
| w2sigm_7      | float64  |
| w2flg_7       | float64  |
| w3mag_7       | float64  |
| w3sigm_7      | float64  |
| w3flg_7       | float64  |
| w4mag_7       | float64  |
| w4sigm_7      | float64  |
| w4flg_7       | float64  |
| w1mag_8       | float64  |
| w1sigm_8      | float64  |
| w1flg_8       | float64  |
| w2mag_8       | float64  |
| w2sigm_8      | float64  |
| w2flg_8       | float64  |
| w3mag_8       | float64  |
| w3sigm_8      | float64  |
| w3flg_8       | float64  |
| w4mag_8       | float64  |
| w4sigm_8      | float64  |
| w4flg_8       | float64  |
| w1magp        | float64  |
| w1sigp1       | float64  |
| w1sigp2       | float64  |
| w1k           | float64  |
| w1ndf         | int64    |
| w1mlq         | float64  |
| w1mjdmin      | float64  |
| w1mjdmax      | float64  |
| w1mjdmean     | float64  |
| w2magp        | float64  |
| w2sigp1       | float64  |
| w2sigp2       | float64  |
| w2k           | float64  |
| w2ndf         | int64    |
| w2mlq         | float64  |
| w2mjdmin      | float64  |
| w2mjdmax      | float64  |
| w2mjdmean     | float64  |
| w3magp        | float64  |
| w3sigp1       | float64  |
| w3sigp2       | float64  |
| w3k           | float64  |
| w3ndf         | int64    |
| w3mlq         | float64  |
| w3mjdmin      | float64  |
| w3mjdmax      | float64  |
| w3mjdmean     | float64  |
| w4magp        | float64  |
| w4sigp1       | float64  |
| w4sigp2       | float64  |
| w4k           | float64  |
| w4ndf         | int64    |
| w4mlq         | float64  |
| w4mjdmin      | float64  |
| w4mjdmax      | float64  |
| w4mjdmean     | float64  |
| rho12         | float64  |
| rho23         | float64  |
| rho34         | float64  |
| q12           | float64  |
| q23           | float64  |
| q34           | float64  |
| xscprox       | float64  |
| w1rsemi       | float64  |
| w1ba          | float64  |
| w1pa          | float64  |
| w1gmag        | float64  |
| w1gerr        | float64  |
| w1gflg        | float64  |
| w2rsemi       | float64  |
| w2ba          | float64  |
| w2pa          | float64  |
| w2gmag        | float64  |
| w2gerr        | float64  |
| w2gflg        | float64  |
| w3rsemi       | float64  |
| w3ba          | float64  |
| w3pa          | float64  |
| w3gmag        | float64  |
| w3gerr        | float64  |
| w3gflg        | float64  |
| w4rsemi       | float64  |
| w4ba          | float64  |
| w4pa          | float64  |
| w4gmag        | float64  |
| w4gerr        | float64  |
| w4gflg        | float64  |
| tmass_key     | float64  |
| r_2mass       | float64  |
| pa_2mass      | float64  |
| n_2mass       | int64    |
| j_m_2mass     | float64  |
| j_msig_2mass  | float64  |
| h_m_2mass     | float64  |
| h_msig_2mass  | float64  |
| k_m_2mass     | float64  |
| k_msig_2mass  | float64  |
| x             | float64  |
| y             | float64  |
| z             | float64  |
| spt_ind       | int64    |
| htm20         | int64    |
| healpix_k0    | category |
| healpix_k5    | category |
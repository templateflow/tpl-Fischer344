"""Write tpl-Fischer344_T2w.nii.gz from the authors' file on Zenodo.

The authors' template, Fischer344_template.nii of Fischer344_nii_v4.zip
(https://doi.org/10.5281/zenodo.3900544), is a float32 image with values from 0 to 18283.29.
The copy TemplateFlow took in July 2020 held int16 values about 1.5522 times those, with
15,748 distinct levels and a step of about +4 above the authors' 9,300; how it was made is
not recorded.

This script reads the authors' values x and stores round(x / slope) in int16, with
scl_slope = max(x[x > 0]) / 32767 and scl_inter 0: the file reads as the authors' values
within half a step. A value that does not fit in int16 stops the script instead of wrapping.
Grid and affine follow the authors' file; the sform and qform carry code 5 (template).

Usage: python rescale_t2w.py ZENODO_TEMPLATE OUT_FILE
e.g.   python rescale_t2w.py Fischer344_template.nii tpl-Fischer344_T2w.nii.gz
"""

import sys

import nibabel as nb
import numpy as np

src, out = sys.argv[1:3]
im = nb.load(src)
x = im.get_fdata(dtype=np.float64)
slope = x[x > 0].max() / np.iinfo(np.int16).max
data = np.round(x / slope)
if data.min() < np.iinfo(np.int16).min:
    raise SystemExit(f'{src}: {x.min():g} does not fit in int16 with scl_slope {slope:g}')
hdr = im.header.copy()
hdr.set_data_dtype(np.int16)
nii = nb.Nifti1Image(data.astype(np.int16), im.affine, hdr)
nii.header.set_slope_inter(slope, 0.0)
nii.header.set_sform(im.affine, 5)
nii.header.set_qform(im.affine, 5)
nii.header.set_xyzt_units(xyz='mm')
nii.to_filename(out)

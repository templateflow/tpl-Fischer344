"""Write a hemisphere mask of tpl-Fischer344 from the authors' file, on the template's grid.

The authors' hemisphere masks, Fischer344_template_leftHemMask.nii and
Fischer344_template_rightHemMask.nii of Fischer344_nii_v4.zip
(https://doi.org/10.5281/zenodo.3900544), hold arrays on the template's 287 x 477 x 211 grid,
but their sform swaps the first and third axes (axis codes SAR): it was written by mnc2nii
from MINC files without direction cosines. The copies TemplateFlow took in July 2020 were
reoriented through that sform, so their x and z axes were swapped in world space and the
masks no longer covered the brain.

This script writes the authors' array as uint8 with the affine of the authors' template
(Fischer344_template.nii), whose grid it shares: read that way, the two masks split the
brain at the midline. The sform and qform carry code 5 (template).

Usage: python fix_hemi_masks.py ZENODO_HEMI_MASK ZENODO_TEMPLATE OUT_FILE
e.g.   python fix_hemi_masks.py Fischer344_template_leftHemMask.nii Fischer344_template.nii \
           tpl-Fischer344_hemi-L_desc-brain_mask.nii.gz
"""

import sys

import nibabel as nb
import numpy as np

src, ref, out = sys.argv[1:4]
im, tpl = nb.load(src), nb.load(ref)
data = np.asanyarray(im.dataobj)
if data.shape != tpl.shape:
    raise SystemExit(f'{src}: shape {data.shape} is not the shape of {ref}, {tpl.shape}')
if not set(np.unique(data).tolist()) <= {0, 1}:
    raise SystemExit(f'{src}: values other than 0 and 1')
nii = nb.Nifti1Image(data.astype(np.uint8), tpl.affine)
nii.header['descrip'] = im.header['descrip']
nii.header.set_sform(tpl.affine, 5)
nii.header.set_qform(tpl.affine, 5)
nii.header.set_xyzt_units(xyz='mm')
nii.to_filename(out)

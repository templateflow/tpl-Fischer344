# MRI-Derived Neuroanatomical Atlas of the Fischer 344 Rat Brain

A T2-weighted MRI template of the adult Fischer 344 rat brain at 60 μm, the average of in vivo scans
of 41 rats aged four months, with an atlas of 71 structures drawn by hand on it, tissue probability
maps, and brain and hemisphere masks. Goerzen et al. (2020) built it at McGill University and the
Douglas Mental Health University Institute, in Montreal; to their knowledge, it is
"the first MRI atlas created using Fischer 344 rats".
The authors distribute it, in MINC 2.0 and NIfTI, in their Zenodo record
https://doi.org/10.5281/zenodo.3555555 (all versions); TemplateFlow holds version v4
(https://doi.org/10.5281/zenodo.3900544).
TemplateFlow's other rat templates, WHS and RESILIENT, are independent of it.

## Participants

Of 44 Fischer 344 rats scanned at four months of age, 3 were excluded for motion artefacts.
The remaining 41 (24 males, 17 females) were 130 ± 7 days old and weighed 282 ± 60 g on average.
They came from two breeding colonies: 9 were wild-type offspring of hemizygous TgF344-AD males and
F344/NHsd wild-type females, and 32 offspring of F344/NHsd wild-type parents. All were genotyped to
exclude the transgenes, and the authors found no significant anatomical differences between the two
colonies. The counts the paper gives per colony, "(3 F, 6 M)" and "(14 F, 16 M)", add up to 39 rats
and 22 males, not to its 41 rats and 24 males.

Each rat had one T2-weighted 3D RARE scan, in vivo under isoflurane anaesthesia, on a 7 T Bruker
Biospec 70/30 at the Douglas Centre d'Imagerie Cérébrale: TR 325 ms, echo spacing 10.8 ms,
RARE factor 6, effective TE 32.4 ms, matrix 256 × 180 × 157, 114 μm isotropic, 19 min 35 s.
The authors note that the atlas "may not be applicable to significantly older or younger rats" and
has not been validated in other strains.

## Methods

Each scan was converted from DICOM to MINC, masked with an Otsu threshold (Otsu, 1979) and corrected
for intensity non-uniformity with N4 (Tustison et al., 2010), weighted by that mask. The template
was then built in two stages with the `MBM.py` pipeline of Pydpiper (Friedel et al., 2014) and the
MINC-toolkit-v2:

1. A rigid (LSQ6) and then a pairwise affine (LSQ12) alignment of all scans, followed by an
   iterative series of nonlinear alignments, gave a first average. It was upsampled to 60 μm,
   skull and non-brain tissue were masked out by hand, and it was rotated 5 degrees
   "to centre and square the image in the coronal view".
2. A whole-brain mask was drawn by hand on that first average, in Display (MINC-toolkit-v2), and the
   intensity normalization of the scans was redone with it, to exclude non-brain regions. `MBM.py`
   ran again on these scans, starting from the first average; its average, at 60 μm, is the
   template.

The paper does not give the number of nonlinear iterations, their parameters or the version of
Pydpiper. It says the rotation was "about the z-axis"; the transform in the authors' MINC files
rotates about the template's y (posterior to anterior) axis, presumably the paper's z, the scanner's
bore axis. The paper describes no symmetrization, and no source gives the origin of the coordinates:
x = 0 lies about 0.6 mm right of the brain's midline.

The tissue probability maps were made after the atlas (below). Its labels gave masks of gray matter,
white matter and CSF; brain voxels without a label went to CSF if their intensity was above 2500,
and to a fourth class, other tissue, otherwise. These four masks, smoothed with a Gaussian
(sigma 1 voxel), were the priors (weight 0.5) of an Atropos classification of the template
(Avants et al., 2011).
The hemisphere masks were added in version v3 of the authors' record (March 2020); no source says
how they were made.

## Atlases

The atlas of Goerzen et al. (2020) labels 71 structures and substructures, from the olfactory bulb
to the first slice of the spinal cord, which the first author drew by hand on the template from its
T2-weighted contrast and the rat brain atlas of Paxinos and Watson (2007). 45 structures have a
label in each hemisphere and 26 a single label, 116 labels in all.
[docs/atlases/Goerzen2020.md](docs/atlases/Goerzen2020.md) describes how it was made and its files.

## Files

The files come from the NIfTI archive of version v4 of the authors' record
(`Fischer344_nii_v4.zip`); Eilidh MacNicol contributed them to TemplateFlow in July 2020
(templateflow/templateflow#78). The paper cites version v3 (https://doi.org/10.5281/zenodo.3700210);
v4 has the same images, with new file names and a corrected header for the labels. TemplateFlow
stored the atlas, the brain and hemisphere masks and the tissue classification as uint8, and the
probability maps as the authors' float32 arrays.

In December 2026, TemplateFlow wrote the T2w and the hemisphere masks again from the authors' files
(see `CHANGES`). The T2w is the authors' template (`Fischer344_template.nii`, float32, 0 to
18,283.29), stored as int16 with a scaling slope (`scl_slope` = max / 32767, about 0.558,
`scl_inter` 0; `scripts/rescale_t2w.py`), so it reads as the authors' values within 0.28. The copy
of July 2020 held whole numbers about 1.552 times the authors' values, and about 4 more where the
authors' values exceed 9,300 (some 2,400 voxels); how it was made is not recorded. The hemisphere
masks are the authors' arrays, as uint8 with the affine of the authors' template, whose grid they
share (`scripts/fix_hemi_masks.py`). The copies of July 2020 had been reoriented through the sform
of the authors' files, which swaps the first and third axes, so they lay off the brain; now they
split the brain mask at its midline and cover 99.5% of it. Every image now carries NIfTI sform and
qform codes 5 (template) instead of 4 (MNI152) (`scripts/set_xform_codes.py`); the other images keep
their data. The atlas and the tissue classification keep their labels, stored as int16 without
scaling instead of uint8 (`scripts/set_storage.py`).

`res-1_desc-tissues_dseg` is the authors' tissue classification, nonzero exactly in the brain mask,
where the four probability maps sum to 1. No source states the meaning of its labels: its table
(`tpl-Fischer344_desc-tissues_dseg.tsv`) gives 1 gray matter, 2 white matter, 3 CSF and 4 other,
inferred from the order of the paper's priors ("GM, WM, CSF, and other"), from the authors' MINC
histories, which make the four maps from Atropos posteriors 1 to 4 in that order, and from the maps
(each class has a mean probability of 0.89 to 0.99 in its own map).

`res-1_desc-BrainCerebellumExtraction_mask` is not one of the authors' files: TemplateFlow made it
in July 2020, as a dilation of the brain mask by about 1.4 mm, with a tool and parameters that were
not recorded. It is the registration mask that the brain-extraction workflows of niworkflows
(https://github.com/nipreps/niworkflows) and nirodents (https://github.com/nipreps/nirodents) look
up by this name; it is not a brain mask.

| Files | Content |
|---|---|
| `res-1` `T2w` | The template, at 0.06 mm (287 × 477 × 211 voxels) |
| `res-1` `desc-brain_mask` | Brain mask, drawn by hand by the authors |
| `hemi-L`, `hemi-R` `res-1` `desc-brain_mask` | Masks of the left and right hemispheres |
| `res-1` `label-{GM,WM,CSF,other}_probseg` | Tissue probability maps |
| `res-1` `desc-tissues_dseg` | Tissue classification (above) |
| `res-1` `desc-BrainCerebellumExtraction_mask` | Registration mask, made by TemplateFlow (above) |
| `atlas-Goerzen2020` | The atlas (above) |

## License

The template and its atlas are distributed under CC BY 4.0 (`CC-BY-4.0`, in `LICENSE`), the license
of every version of the authors' Zenodo record. Before TemplateFlow 2.0, TemplateFlow gave their
license as "CC-by-nc-sa-4.0 International", which no source of the authors supports.

## References

- Avants BB, Tustison NJ, Wu J, Cook PA, Gee JC (2011). An open source multivariate framework for
  n-tissue segmentation with evaluation on public data. Neuroinformatics 9(4):381-400.
  https://doi.org/10.1007/s12021-011-9109-y
- Friedel M, van Eede MC, Pipitone J, Chakravarty MM, Lerch JP (2014). Pydpiper: a flexible toolkit
  for constructing novel registration pipelines. Front Neuroinform 8:67.
  https://doi.org/10.3389/fninf.2014.00067
- Goerzen D, Fowler C, Devenyi GA, Germann J, Madularu D, Chakravarty MM, Near J (2020). An
  MRI-derived neuroanatomical atlas of the Fischer 344 rat brain. Sci Rep 10(1):6952.
  https://doi.org/10.1038/s41598-020-63965-x
- Goerzen D, Fowler C, Devenyi G, Germann J, Madularu D, Chakravarty M, Near J (2020). An
  MRI-Derived Neuroanatomical Atlas of the Fischer 344 Rat Brain (v4) [Data set]. Zenodo.
  https://doi.org/10.5281/zenodo.3900544 (all versions: https://doi.org/10.5281/zenodo.3555555)
- Otsu N (1979). A threshold selection method from gray-level histograms. IEEE Trans Syst Man Cybern
  9(1):62-66. https://doi.org/10.1109/TSMC.1979.4310076
- Paxinos G, Watson C (2007). The Rat Brain in Stereotaxic Coordinates. London: Academic Press.
- Tustison NJ, Avants BB, Cook PA, Zheng Y, Egan A, Yushkevich PA, Gee JC (2010). N4ITK: improved N3
  bias correction. IEEE Trans Med Imaging 29(6):1310-1320. https://doi.org/10.1109/TMI.2010.2046908

# Goerzen2020: the Fischer 344 rat brain atlas

The atlas of Goerzen et al. (2020) labels 71 structures and substructures of the adult Fischer 344
rat brain on this template, from the olfactory bulb to the first slice of the spinal cord:
4 ventricular, 44 gray matter and 23 white matter structures, after the matter type the authors give
each. 45 structures have a label in each hemisphere and 26 have a single label for both, 116 labels
in all. Until TemplateFlow 2.0 it was named `atlas-v4`, after the version of the authors' Zenodo
record that TemplateFlow holds.

## Methods

Dana Goerzen, the first author, drew the labels on the template in Display, of the MINC-toolkit-v2
(version 1.9.16), from its T2-weighted contrast together with the paper atlas of Paxinos and Watson
(2007), which, with anatomical landmarks, set the boundaries where the contrast did not show them.
Each coronal slice was drawn separately, in both hemispheres, and the sagittal and axial views were
used to check the result.
Structures with clear contrast came first (fibre tracts, ventricles, caudoputamen), then the
peripheral regions (olfactory bulb, brainstem, cerebellum), and last the inner nuclei of poorer
contrast, delineated with the Paxinos and Watson atlas and against the structures already drawn.
The Supplementary Information of the paper describes the boundaries of each structure.

Where the contrast did not separate structures, the atlas groups them:

- the cortex label also contains the amygdala nuclei;
- the CA1, CA2 and CA3 subfields of the hippocampus are one structure (abbreviation "CA1");
- the thalamic nuclei are, "for the most part", one structure, and so are the hypothalamic nuclei
  and the hindbrain nuclei;
- the corpus callosum, external capsule, dorsal hippocampal commissure and alveus are one structure,
  and the cerebellar white matter and arbor vitae another;
- the substantia nigra (pars reticulata and pars compacta) is one structure;
- the basal forebrain contains the preoptic area, nucleus basalis, diagonal band of Broca and
  substantia innominata.

The authors' Zenodo record has three versions: v_2 (November 2019), whose note reads
"comprehensively modified label definitions for increased accuracy of segmentation"; v3 (March
2020), "modified hippocampal and basal forebrain labels for increased label accuracy"; and v4 (June
2020), with the labels of v3 and direction cosines added to the header of its MINC labels file.

The paper's abstract describes the atlas as "a 60 μm isotropic image volume composed of 256 coronal
slices"; the files have 477 coronal slices, 460 of them labelled. The 256 is presumably the matrix
of the scans along their rostral/caudal readout.

The authors computed the volume of each structure in each of the 41 scans with RMINC (`anatGetAll`),
from the Jacobian determinants of the scans' registrations, and report its mean and standard
deviation, for all rats and by sex (Table 2 of the paper). No source reports an evaluation of the
labels themselves, such as a second delineation.

## Files

- `tpl-Fischer344_atlas-Goerzen2020_res-1_dseg.nii.gz`: the labels, on the template's grid
  (0.06 mm), the array of the authors' `Fischer344_template_labels.nii` stored as int16
  without scaling.
- `tpl-Fischer344_atlas-Goerzen2020_dseg.tsv`: one row per label, from the sheet "labels" of the
  authors' `Fischer344_Label_Hierarchy.xlsx`, since TemplateFlow 2.0 in the BIDS columns `index`,
  `name` and `abbreviation` and three more, which `tpl-Fischer344_atlas-Goerzen2020_dseg.json`
  describes: `hemisphere` (L for the authors' "Left Label Value", R for their "Right Label Value",
  n/a for a structure with a single label), `matter_type` (G gray matter, W white matter, V
  ventricular; the paper speaks of "GM, WM or CSF") and `region`, the authors' grouping of the
  structures.

The two labels of a structure are not always adjacent numbers (thalamus 156 and 242, olfactory
nuclei 41 and 248). In all 45 pairs, the label the authors give as left has its centre to the left
of its partner's.

In December 2026, TemplateFlow corrected two slips of the authors' table: labels 225 and 226, the
cerebral peduncle, had the abbreviation "Cpu", next to "CPu" for the caudoputamen, and now have
"cp", the abbreviation of the paper's Figure 2 ("cp, cerebral peduncles"); label 161 is now the
"Commissure of the Superior Colliculus" (was "Collicuus"). TemplateFlow 2.0 also removed trailing
spaces from names and regions. The rest is as the authors give it, including "CA1" for all CA
subfields and the `region` values, among them "Hippocampal" for the substantia nigra, "Hindbrain"
for the cerebral peduncle, and "Midbrain" for the thalamus, the hypothalamus and the pons.

The authors distribute the atlas with the template, in MINC 2.0 and NIfTI, in their Zenodo record
https://doi.org/10.5281/zenodo.3555555; TemplateFlow holds version v4
(https://doi.org/10.5281/zenodo.3900544).

## License

CC BY 4.0 (Creative Commons Attribution 4.0 International), as the authors' Zenodo record states.

## References

- Goerzen D, Fowler C, Devenyi GA, Germann J, Madularu D, Chakravarty MM, Near J (2020). An
  MRI-derived neuroanatomical atlas of the Fischer 344 rat brain. Sci Rep 10(1):6952.
  https://doi.org/10.1038/s41598-020-63965-x
- Goerzen D, Fowler C, Devenyi G, Germann J, Madularu D, Chakravarty M, Near J (2020). An
  MRI-Derived Neuroanatomical Atlas of the Fischer 344 Rat Brain (v4) [Data set]. Zenodo.
  https://doi.org/10.5281/zenodo.3900544 (all versions: https://doi.org/10.5281/zenodo.3555555)
- Paxinos G, Watson C (2007). The Rat Brain in Stereotaxic Coordinates. London: Academic Press.

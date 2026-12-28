# KIDINNU — galaxy morphology and observational research

**Project status:** active private website, owner Robert Mercer Jr.; private hosting metadata last reviewed December 28, 2026 (source version 5). AI-assisted application created with Orion. Feature descriptions are based on the captured published interface associated with this version, not an independent code audit.

## Problem statement

How can a personal scientific information system guide a human observer through galaxy morphology classification while preserving observation provenance, ambiguity and the boundary between candidate imagery and confirmed catalog identities?

The application supports Robert's interest in astronomy, developed during his undergraduate physics degree and astronomy minor. It provides an atlas, viewing workflow, observational notebook, progress tracking, and research lab.

## Observed application capabilities

- A curated starter image library and a live archive discovery interface for public MAST observation previews.
- Webb and Roman collection filters, classification/review status, and catalog-matched entries where available.
- Known-target practice and observer notes for image-level evidence; an explicit distinction between image observations and verified catalog objects.
- A private, browser-local observing notebook with a backup workflow.
- The interface says that notes and classifications are not submitted to MAST or Galaxy Zoo. Previews are not calibrated pixel measurements.

These are observed interface features, not evidence that the archive connection, image provenance, label accuracy or storage persistence has passed independent verification. The captured interface contains Roman-labeled collections; their actual mission/data-product provenance must be verified before scientific claims are made.

## Conceptual workflow

```mermaid
flowchart LR
    A[Curated or public preview] --> B[View and inspect]
    B --> C[Select object or field]
    C --> D[Record evidence and uncertainty]
    D --> E[Private notebook]
    E --> F[Review against catalog]
```

## Scientific basis

Visual morphology classification is an established research approach. Galaxy Zoo demonstrated large-scale citizen-assisted visual classification of Sloan Digital Sky Survey galaxies (Lintott et al., 2008). KIDINNU is a distinct personal educational tool; it is not affiliated with Galaxy Zoo and should not be represented as contributing classifications to that project.

The Mikulski Archive for Space Telescopes (MAST), operated by STScI, provides astronomical data access. A preview alone is not sufficient for quantitative photometry, confirmed redshift, physical galaxy association or definitive object identification. Misidentification, image depth, resolution, wavelength effects and projection can affect visual judgments.

## Proposed validation plan

| Test | Expected evidence | Status |
|---|---|---|
| Known catalog target review | Compare observation identifier, coordinates and catalog provenance | Not independently verified |
| Morphology rubric | Consistent criteria for spiral, elliptical, irregular, merger candidates and uncertain objects | Proposed |
| Repeat observation | Assess intra-observer agreement on blinded duplicate images | Proposed |
| Uncertain/multiple-object field | Separate field observation from confirmed object identification, preserve ambiguity | Proposed |
| Notebook persistence and export | Round-trip synthetic notes on the same browser and backup restore | Not independently verified |
| Archive data attribution | Record archive/product identifiers, instrument, release and observation dates; verify redistribution rights | Proposed |

Report agreement with a verified comparison sample using a confusion matrix and percentage agreement or Cohen's kappa when the study design and label assumptions permit. Do not report accuracy until verified labels and an evaluation have been collected. No private observation notes or astronomical image copies are included here.

## Contribution and academic relevance

Robert defined the research workflow and iterated on the desired classification detail with Orion; Orion assisted with the application development. The applicant should confirm specific architecture, implementation and testing contributions before using this project in admissions. The project illustrates requirements refinement, data provenance, human-in-the-loop decision workflows and scientific software usability, complementing the applicant's physics background and operations research interests.

## References

Lintott, C. J., et al. (2008). Galaxy Zoo: morphologies derived from visual inspection of galaxies from the Sloan Digital Sky Survey. *Monthly Notices of the Royal Astronomical Society*, 389(3), 1179–1189. https://doi.org/10.1111/j.1365-2966.2008.13689.x

Space Telescope Science Institute. Roman User Documentation: Accessing WFI Data. https://roman-docs.stsci.edu/data-handbook/accessing-wfi-data

These references support the scientific context, not claims of validation or direct use of a specific archive product.

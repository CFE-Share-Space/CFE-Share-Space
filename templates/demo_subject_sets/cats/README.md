# Cats demo subject set

Fifteen cat photographs for trying a custom front end with a dedicated test
project and workflow. Each subject has one JPEG image.

## Files

- `cat01.jpg` through `cat15.jpg`: the supplied `test_subjects/cat1.jpg` through
  `cat15.jpg`, renamed in numeric order. Each image is 250 × 250 pixels.
  After applying EXIF orientation, the longer side is center-cropped to match
  the shorter side, then the square is resized with Lanczos resampling and
  saved as an RGB JPEG at quality 90. Images are not stretched or padded.
- `manifest.csv`: one row per image, with a stable local `subject_id` and a
  `filename` column identifying the image to upload. Local subject IDs are
  labels, not Panoptes resource IDs.

## Upload and use

1. In Zooniverse Project Builder, create a subject set in a dedicated test project.
2. Upload `manifest.csv` and the 15 JPEGs together, using `filename` as the image
   file column. Do not include this README in the upload.
3. Attach the subject set to your test workflow and save it.
4. Use the numeric project, workflow and subject-set IDs assigned by Panoptes
   when configuring either [CFE starter](../../../template_projects/README.md).
   See the [setup guide](../../../template_projects/docs/SETUP.md) for details.

These files do not upload themselves or change either starter's offline demo.
Original image sources and license information were not supplied with
`test_subjects`; this directory does not assert a new license for the photographs.

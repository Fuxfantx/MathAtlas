---
name: Correction
description: Report a wrong count, path, pin, quotation, or link
title: "[Correction]: "
labels: ["correction"]
body:
  - type: markdown
    attributes:
      value: |
        Thanks for helping keep MathAtlas accurate. Please anchor the correction to a source.
  - type: input
    id: page
    attributes:
      label: Page
      description: Repository-relative path, for example `pnp/04-case-studies.md`.
    validations:
      required: true
  - type: textarea
    id: current
    attributes:
      label: Current text
      description: Quote the sentence or table row that is wrong.
    validations:
      required: true
  - type: textarea
    id: correction
    attributes:
      label: Correct text
      description: What should it say?
    validations:
      required: true
  - type: textarea
    id: evidence
    attributes:
      label: Evidence
      description: Repository, commit, file path, declaration or line, and (if possible) a link.
    validations:
      required: true
  - type: checkboxes
    id: checks
    attributes:
      label: Checks
      options:
        - label: I searched existing issues and this is not a duplicate.
          required: true
        - label: I have not included credentials, private data, or local absolute paths.
          required: true

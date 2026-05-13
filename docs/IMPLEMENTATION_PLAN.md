# Implementation Plan

This plan intentionally starts small. Each step should be a bounded Codex task with inspection, acceptance criteria, implementation, verification, and a short report.

## Proposed Minimal Structure

Create implementation files only when the matching task begins:

```text
cases/lumi-beauty-landing/
  README.md
  docs/
  app/
    main.py
    config.py
    notifications.py
    templates/
      base.html
      index.html
    static/
      css/
        styles.css
  tests/
    test_booking.py
  requirements.txt
  .env.example
```

The structure may be adjusted if the implementation discovers a simpler fit.

## Task 01: Documentation Scaffold

Create the case folder and planning documentation only.

Acceptance:
- Requested markdown files exist.
- Business, design direction, acceptance criteria, implementation plan, and next Codex tasks are documented.
- No application code, dependency installation, templates, static files, or secrets are added.

## Task 02: Minimal FastAPI Skeleton

Add the smallest runnable FastAPI app.

Acceptance:
- `requirements.txt` lists only required runtime and test dependencies.
- App serves a simple Jinja-rendered page.
- `.env.example` documents expected configuration without real secrets.
- README includes initial local setup and run commands.
- A smoke test confirms the page responds.

## Task 03: Content Model and Landing Page Template

Build the first full HTML page with realistic content.

Acceptance:
- Page includes hero, services, process, trust, booking, and contact sections.
- Copy is specific to Lumi Beauty Studio and contains no lorem ipsum.
- CTAs and in-page links work.
- No Telegram behavior is faked.

## Task 04: Tailwind Styling and Responsive Polish

Add TailwindCSS setup or a practical Tailwind workflow appropriate for the repo.

Acceptance:
- Responsive layout works on mobile, tablet, and desktop.
- Design follows `DESIGN_DIRECTION.md`.
- Text, buttons, and form controls do not overflow.
- Visual style avoids generic AI/template aesthetics.

## Task 05: Booking Form Validation

Implement server-side booking form handling.

Acceptance:
- Required fields are validated.
- Invalid submissions re-render with useful field-level or form-level errors.
- Valid submissions reach the notification layer.
- Tests cover required-field validation and successful form parsing.

## Task 06: Telegram Notification Integration

Add Telegram notification sending using explicit configuration.

Acceptance:
- Bot token and chat ID are read from environment variables.
- Missing configuration fails clearly unless an explicit documented development mode is used.
- Telegram API failures surface useful error context.
- Tests cover message formatting and expected failure paths without using real secrets.

## Task 07: README and Deploy Readiness

Finalize practical documentation and deployment notes.

Acceptance:
- README has setup, run, test, environment, and deploy sections.
- `.env.example` is complete and safe.
- Deployment checklist is realistic for a small Python app.
- Final smoke checks pass.

## Task 08: Portfolio QA Pass

Perform a focused quality pass.

Acceptance:
- Responsive review is completed.
- Broken links are checked.
- No lorem ipsum or obvious placeholders remain.
- Remaining risks are documented.


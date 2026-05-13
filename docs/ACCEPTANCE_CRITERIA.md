# Acceptance Criteria

## Repository and Structure

- The case lives under `cases/lumi-beauty-landing/`.
- Project files are organized simply and predictably.
- The README explains the case goal, stack, setup, environment variables, local run command, and deployment notes once implementation exists.
- No unrelated repository files are rewritten.
- No production secrets are committed.

## Landing Page UI

- The page is responsive across mobile, tablet, and desktop.
- The first viewport clearly presents Lumi Beauty Studio, the core service offer, location context, and a primary booking CTA.
- Sections have realistic business content: services, prices or starting prices, process, trust details, and contact/location information.
- Copy contains no lorem ipsum and no obvious placeholder marketing text.
- Visual design avoids generic AI/SaaS gradients, random glow effects, default glassmorphism, repetitive template cards, and noisy animations.
- Text contrast, spacing, and hierarchy are polished enough for a portfolio case.
- Navigation and CTAs work without broken in-page links.

## Booking Form

- The page includes a booking request form with at least:
  - client name
  - contact method, such as phone or Telegram handle
  - selected service
  - preferred date or time window
  - optional comment
- Server-side validation rejects missing required fields with useful messages.
- Successful submission shows a clear success state.
- Failed submission shows a clear error state without hiding the problem.
- The implementation does not fake confirmed booking availability.

## Telegram Notification Integration

- Booking submissions are sent to Telegram through a real integration path using configured environment variables.
- Missing Telegram configuration fails clearly in development or disables sending only through an explicit documented development mode.
- Telegram errors are surfaced with useful context and are not silently swallowed.
- Notification text includes all relevant submitted booking fields.
- No bot token, chat ID, or production secret is committed.

## FastAPI and Jinja2 Implementation

- FastAPI serves the landing page and handles the booking form endpoint.
- Jinja2 templates are used for server-rendered HTML.
- Static assets and Tailwind output are organized cleanly.
- Configuration is explicit and easy to inspect.
- Error handling catches only expected exceptions.

## Deploy Readiness

- README includes local setup and run instructions.
- README includes required environment variables and example values without real secrets.
- README includes a short deployment checklist suitable for a simple Python hosting target.
- App can be started locally with documented commands after dependencies are installed.
- The final implementation includes a basic smoke check or test for the page and booking validation.

## Verification

- Relevant tests, smoke checks, lint checks, or build checks are run when available.
- Manual responsive review is performed before marking the case complete.
- Final report includes changed files, verification result, and remaining risks.


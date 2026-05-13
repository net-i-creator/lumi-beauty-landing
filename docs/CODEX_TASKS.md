# Codex Tasks

Use these prompts in order. Each task should begin by reading `AGENTS.md` and the case docs, then inspecting the current case folder before changing files.

## 01. Create Documentation Scaffold

Create `cases/lumi-beauty-landing/` with:

- `README.md`
- `docs/CASE_BRIEF.md`
- `docs/DESIGN_DIRECTION.md`
- `docs/ACCEPTANCE_CRITERIA.md`
- `docs/IMPLEMENTATION_PLAN.md`
- `docs/CODEX_TASKS.md`

Do not create app code, templates, static files, dependencies, or secrets.

## 02. Add Minimal FastAPI Skeleton

Create the smallest runnable FastAPI and Jinja2 app for the case.

Requirements:
- Add only necessary files.
- Add `requirements.txt`.
- Add `.env.example` with safe placeholder variable names only.
- Serve one simple page through Jinja2.
- Add a smoke test for the page response.
- Update README with local setup and run instructions.

Do not implement final design or Telegram sending yet.

## 03. Build Realistic Landing Page Content

Implement the first complete Jinja page content for Lumi Beauty Studio.

Requirements:
- Hero, services, process, trust, booking, and contact sections.
- Specific beauty studio copy with no lorem ipsum.
- Real CTA flow to the booking form.
- Simple semantic HTML that can be styled cleanly later.

Do not add fake availability or fake confirmed bookings.

## 04. Add Tailwind Styling and Responsive Layout

Add TailwindCSS styling using the simplest practical workflow for this repo.

Requirements:
- Mobile, tablet, and desktop responsive layouts.
- Design follows `docs/DESIGN_DIRECTION.md`.
- Strong typography, careful spacing, readable contrast.
- No generic AI gradients, glow effects, glassmorphism, or repetitive template feel.
- Verify the page visually after implementation.

## 05. Implement Booking Form Validation

Add server-side handling for booking requests.

Requirements:
- Validate name, contact method, selected service, and preferred time.
- Re-render useful validation errors.
- Show a clear success state after a valid submission.
- Add tests for invalid and valid submissions.

Do not fake a final confirmed appointment.

## 06. Add Telegram Notification Integration

Connect valid booking submissions to Telegram notifications.

Requirements:
- Read bot token and chat ID from environment variables.
- Format a clear manager-facing notification message.
- Surface missing config and Telegram API errors with useful context.
- Add tests for message formatting and error paths without real secrets.
- Update README and `.env.example`.

Do not commit real tokens or chat IDs.

## 07. Prepare for Deployment

Make the case easy to run and deploy.

Requirements:
- README includes setup, run, test, environment, and deploy checklist.
- App startup is documented.
- Required environment variables are listed.
- Smoke checks pass.

Do not introduce an unnecessary deployment platform lock-in.

## 08. Final Portfolio QA

Perform a final quality pass.

Requirements:
- Check responsive UI.
- Check broken links.
- Check copy for placeholders and generic sections.
- Run available tests or smoke checks.
- Report remaining risks and practical next steps.


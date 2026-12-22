# Pattern: File Upload

## What It Is

Interfaces for users to add files to the system — via picker, drag-and-drop, or paste.

## When to Use

- Any feature accepting documents, images, media, or data files.

## When NOT to Use

- For single small inputs (use a plain file input inline).
- When the file type/size constraints aren't clear — confusing uploaders are worse than none.

## Anatomy — Drop Zone

- **Visual target**: dashed border or distinct surface, clearly "droppable".
- **Instructions**: "Drag files here or click to browse" + accepted types/sizes.
- **Browse button**: always present — drag-drop isn't discoverable alone and doesn't work everywhere.
- **Constraints upfront**: "PNG, JPG up to 10MB" before upload, not after failure.

## Anatomy — Upload List

Each file gets a row/card showing:

- **Name + icon**: file type recognizable.
- **Size/type metadata**.
- **Progress**: per-file progress bar or status.
- **Status**: queued → uploading → processing → complete/error.
- **Actions**: remove/cancel (while pending), retry (on error), preview/download (on complete).

## Behavior Rules

- **Validate early**: check type/size client-side before upload; explain rejections specifically ("File exceeds 10MB limit" not "Upload failed").
- **Per-file status**: partial failures don't block successes; show each file's state independently.
- **Cancel**: allow canceling pending uploads.
- **Retry**: failed uploads offer retry without re-selecting.
- **Limits**: show count/size limits before the user hits them.
- **Paste support**: clipboard paste for images where relevant (great UX win).

## States

| State | Display |
|---|---|
| Idle | Drop zone prompt |
| Drag-over | Highlighted zone, "Drop to upload" |
| Uploading | Progress per file |
| Processing | "Processing…" distinct from upload progress |
| Complete | Check + filename; maybe thumbnail for images |
| Error | Error icon + reason + retry/remove |

## Accessibility

- Browse button is a real button — keyboard accessible.
- Drop zone isn't the only path (browse covers it).
- Upload progress announced via `aria-live` for screen readers.
- File input has a label.
- Error messages identify which file failed and why.

## Mobile

- Tap browse (camera roll / files / camera options via `accept` and `capture` attributes).
- Large touch targets; camera integration for photo-heavy apps.
- Compress/resize images client-side where possible to save bandwidth.

## Anti-Patterns

- Silent failures ("Upload failed" with no reason).
- One bad file blocking the whole batch.
- No way to cancel an in-progress upload.
- Discoverability relying on drag-drop alone.
- Uploading without showing per-file progress.

## Checklist

- [ ] Browse button always available alongside drag-drop.
- [ ] Type/size constraints shown before upload.
- [ ] Client-side validation with specific error messages.
- [ ] Per-file progress and status.
- [ ] Cancel and retry supported.
- [ ] Partial batch failures handled gracefully.
- [ ] Paste support where relevant.
- [ ] Screen-reader announcements for progress/errors.

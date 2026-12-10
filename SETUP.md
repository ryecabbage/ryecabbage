# Profile setup

1. Copy everything here into your `ryecabbage/ryecabbage` repo (replace the old README) and push to `main`.
2. Repo **Settings -> Actions -> General -> Workflow permissions**: choose **Read and write**.
3. **Actions** tab -> `profile-telemetry` -> **Run workflow**. It also runs on its own every 6 hours.
   Until the first run, the telemetry section shows "warming up" placeholders.
4. Optional: add a classic token with `read:user` and `repo` scopes as the secret `PROFILE_PAT`
   to count private contributions.

## Editing the custom graphics

All text in `assets/*.svg` is converted to vector outlines so it looks the same everywhere.
To change any wording (taglines, terminal lines, stack chips), edit the CONTENT section of
`scripts/build_svgs.py`, then:

```bash
pip install -r scripts/requirements.txt
python scripts/build_svgs.py
```

Fonts (Unbounded, Space Grotesk, JetBrains Mono) are bundled under the SIL Open Font License.

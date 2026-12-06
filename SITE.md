# Site setup and maintenance

This fork builds a GitHub Pages site from the README and license in
[`BryanLunduke/SoftwarePoliticsTracker`](https://github.com/BryanLunduke/SoftwarePoliticsTracker),
using the latest commit on its `master` branch. The fork's `master` branch
holds the site configuration; the workflow does not merge upstream into it.

## Enable publishing

1. Commit and push the site files to the fork's default `master` branch.
2. In the fork's **Actions** tab, enable GitHub Actions if prompted.
3. In **Settings → Pages → Build and deployment**, select **GitHub Actions**
   as the source.
4. In **Actions → Build and deploy site**, select **Run workflow** on `master`.
   Once it succeeds, the site should be available at
   <https://cirrus365.github.io/SoftwarePoliticsTracker/>.

The workflow also runs on pushes to the fork's `master` and checks upstream
every 15 minutes. GitHub can delay scheduled runs and may disable schedules in
public repositories after 60 days without repository activity. Run the workflow
manually to refresh immediately. A failed build or deployment is visible in
the Actions tab; the previously published site remains available.

## Build locally

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/prepare_docs.py
python -m mkdocs serve
```

By default, the preparation script uses this checkout's README and license.
To preview a separate upstream checkout, provide its path instead:

```sh
python scripts/prepare_docs.py /path/to/upstream
python -m mkdocs serve
```

Re-run the preparation script after the source README or license changes.
Generated documentation and the built site are ignored by Git.

# Navid Mirnouri

The public site is static. GitHub Pages serves the root homepage and the five articles under blog/. The separate web/ project is outside the Pages build.

## Local preview

Run these commands from this worktree.

```sh
python3 -m http.server 8743 --bind 127.0.0.1
```

Open http://127.0.0.1:8743/ in a browser. Root-relative URLs require an HTTP server. An existing preview on that port can be reused. No frontend install or application server is required.

## Editing

- Edit the homepage, structured data and native disclosure panels in index.html. The blog list between comment markers is generated.
- assets/site.css contains the type scale, colors, layout, media queries and reduced-motion rules. Manrope and IBM Plex Mono are self-hosted with license files.
- assets/site.js enhances the terrain, audio and runtime figures and the query route selector. The primary paths through the site work without scripting.
- The custom height field is generated offline. To change its shape, edit tools/terrain.js, open /tools/terrain.html locally and save both linked WebP files in assets/. Check map marker locations and SVG endpoints after changing peaks. The interactive overlay uses an 800 × 600 coordinate system. Links on the map describe shared engineering topics, not software dependencies.
- assets/social.png is a 1200 × 630 browser capture of the hero with navigation, actions, figure caption and description hidden. Regenerate if the personal identity changes.
- The existing CV, portrait and CNAME stay in their original locations. Project Pages such as /mcp-behave/ are independent deployments.

## Publish writing locally

Use Python 3.12 and a virtual environment. The checked-in HTML is ready to serve. Only writing edits require this build.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-writing.txt
.venv/bin/python build_blog.py new
.venv/bin/python build_blog.py all
```

The new command prompts for a title and creates a draft in writing/. Use an ISO date, category, one-sentence tagline and optional related key (mcp, voice, rag, vec, gemma or stack) in its YAML header. Supply a read_time override if needed. Start headings at level two. Use language-tagged code fences, math fences containing LaTeX, Markdown tables, footnotes, and trusted inline SVG with an accessible title or a local diagram with alt text. The build produces MathML and highlighted code without third-party runtime requests.

Set draft to false to include a new post. Run the build and review blog/*.html, index.html, feed.xml and sitemap.xml together. Only trusted author input is supported. A draft flag omits a source from the index and feed. Removing a source does not delete previously published HTML. Preserve indexed paths or plan a redirect separately. Do not commit sensitive drafts to a public repo.

The five existing articles use HTML fragments with front matter in writing/ to preserve their published bodies. The older blog/posts/ Markdown file is historical. It predates the expanded MCP study and is excluded from the generator. Existing RSS GUIDs stay stable.

## Deployment after approval

1. Review the branch against the base commit and resolve any concurrent edits separately. Keep the existing working copy safe.
2. Rebuild from writing/ if needed. Check git diff --check, node --check assets/site.js and the local preview. Confirm links to the PDF, five articles and separate project sites.
3. Only after approval, merge the reviewed changes into master and push master. The existing Deploy to GitHub Pages workflow publishes automatically on that push. Manual dispatch also deploys.
4. Verify the Pages run, custom-domain homepage, articles, robots.txt, feed.xml, sitemap.xml, social image and /mcp-behave/. No DNS, CNAME or framework change is needed.

The workflow copies static assets, blog/, index_files/, domain and verification files and the PDF. It does not publish writing/, tools/ or review materials.

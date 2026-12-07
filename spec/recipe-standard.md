# Recipe standard

Write one page for one outcome. Start with the reader's goal, the required role and hosting scope. Put the intended version in **Targets Discourse**, even for a draft. Record the exact build, verification date and relevant settings or UI variants only after replaying the procedure. If a version string is shared by multiple builds, record the commit as well.

Before the steps, tell the reader what to prepare and when to stop. After the steps, give a check that proves the result rather than showing that a setting saved. For a permissions change, test an ordinary member and non-member separately; on a public forum, test an anonymous visitor too. Keep rollback explicit and avoid steps that could expose sensitive content again.

Write original instructions and link official references. Capture screenshots from the actual UI on Koloki Demo with fictional data; provide alt text that states what the screenshot helps the reader find. A screenshot illustrates a step but does not prove its outcome. Date changes to the prose separately from changes to the verification status. After a relevant Discourse release, replay the affected steps or label the page **Needs recheck**. Follow the [Demo authoring workflow](demo-authoring.md).

For a page readers should open on their own forum, write `<code data-forum-path>/g</code>`. The path is a copyable fallback and becomes a link when the reader sets **Your forum**. Use ordinary Markdown links for documentation, Discourse Meta and other fixed destinations. Don't put `{{ baseurl }}` in a Markdown link: this preference is set in the browser, not at build time. Use a separate marker for any future preference rather than expanding arbitrary template expressions in page content.

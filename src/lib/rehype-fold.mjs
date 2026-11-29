// Collapses process sections. In a case's front matter, `fold: [3, 4]` lists the H2 sections
// (1-based, in reading order) that start closed. The heading stays a real H2 inside the summary,
// so the table of contents and anchor links keep working.
export default function rehypeFold() {
  return (tree, file) => {
    const fold = new Set(file.data?.astro?.frontmatter?.fold ?? []);
    if (!fold.size) return;
    const out = [];
    let n = 0;
    let open = null;
    for (const node of tree.children) {
      const isH2 = node.type === 'element' && node.tagName === 'h2';
      if (isH2) {
        n += 1;
        open = null;
        if (fold.has(n)) {
          const body = { type: 'element', tagName: 'div', properties: { className: ['more-body'] }, children: [] };
          open = body;
          out.push({
            type: 'element', tagName: 'details', properties: { className: ['more', 'fold'] },
            children: [{ type: 'element', tagName: 'summary', properties: {}, children: [node] }, body],
          });
          continue;
        }
      }
      if (open) open.children.push(node);
      else out.push(node);
    }
    tree.children = out;
  };
}

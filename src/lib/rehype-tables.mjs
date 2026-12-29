// Tables scroll sideways on small screens, so keyboard users must be able to focus them.
import { visit } from 'unist-util-visit';
export default function rehypeTables() {
  return (tree) => visit(tree, 'element', (node) => {
    if (node.tagName === 'table') node.properties.tabIndex = 0;
  });
}

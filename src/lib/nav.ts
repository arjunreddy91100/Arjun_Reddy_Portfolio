import { newsletterLive } from '../config';
import { getPosts, getProjects } from './content';

export interface NavLink {
  label: string;
  href: string;
}

/** Main navigation. Writing, Projects and Newsletter drop out while they have nothing to show. */
export async function getNav(): Promise<NavLink[]> {
  const [posts, projects] = await Promise.all([getPosts(), getProjects()]);
  const links: NavLink[] = [];
  if (projects.length) links.push({ label: 'Projects', href: '/projects/' });
  if (posts.length) links.push({ label: 'Writing', href: '/writing/' });
  links.push({ label: 'About', href: '/about/' });
  if (newsletterLive) links.push({ label: 'Newsletter', href: '/#newsletter' });
  links.push({ label: 'Contact', href: '/#contact' });
  return links;
}

// Site-wide settings. Edit these instead of the page templates.

export const SITE = {
  name: 'Arjun Reddy',
  domain: 'arjunreddy.dev',
  url: 'https://www.arjunreddy.dev',
  title: 'Arjun Reddy · Software Engineer',
  jobTitle: 'Software Engineer',
  location: 'Milwaukee, WI',
  description:
    'Software engineer in Milwaukee building REST APIs, SQL data models, Azure data pipelines and AI tools that stay accurate. Open to Data and AI Engineer roles.',
  ogImage: '/og.png',
  resume: '/assets/Arjun_Reddy_Resume.pdf',
  email: 'arjunreddy0928@gmail.com',
  linkedin: 'https://www.linkedin.com/in/arjunreddyy7/',
  github: 'https://github.com/arjunreddy91100',
  // Shown in the green "available" pill at the top of the homepage. Set to '' to hide it.
  availability: 'Open to Data and AI Engineer roles',
};

// Tag filter pills, in display order. Posts can use other tags too;
// they still show on the post and in /writing when picked from a post.
export const WRITING_TAGS = ['Data Engineering', 'AI', 'Backend', 'Career'];

export const NEWSLETTER = {
  name: 'The Build Log',
  pitch: "What I'm building, what broke and what I learned. One email when there's something worth sending, no spam.",
  // Leave empty until you pick a provider. While empty, the newsletter section and its
  // nav link are hidden, so visitors never type an email into a form that goes nowhere.
  // Buttondown: 'https://buttondown.com/api/emails/embed-subscribe/YOUR_USERNAME'
  // Substack:   'https://YOUR_NAME.substack.com/api/v1/free'
  action: '',
  // Name of the email field the provider expects ('email' for both of the above).
  field: 'email',
};

export const newsletterLive = NEWSLETTER.action.trim() !== '';

// Portfolio content for the Work page and the home page.
//
// "sample" pieces are concept websites for made-up businesses, built to show
// what Code & Scale can make. They are labelled as sample work on the site.
// "own" pieces are Imane's own apps and tools. Their code is private, so they
// have no public link.
// Covers live in public/assets/img/portfolio (scripts/portfolio/make_covers.py).

const cover = (slug) => `/assets/img/portfolio/${slug}.svg`

export const sampleWork = [
  {
    slug: 'brasa',
    title: 'Brasa',
    type: 'Restaurant website',
    summary:
      'A wood-fired restaurant that wants evenings booked, not just admired. One page with the menu, the story and a reservation form.',
    tech: ['HTML', 'CSS', 'JavaScript'],
    href: '/portfolio-projects/01-restaurant-landing/index.html',
  },
  {
    slug: 'summit',
    title: 'Summit Home Services',
    type: 'Local business website',
    summary:
      'A plumbing, heating and electrical company that needs to look trustworthy fast. Four pages: services, why us, reviews and a contact form.',
    tech: ['HTML', 'CSS', 'JavaScript'],
    href: '/portfolio-projects/02-local-business-website/index.html',
  },
  {
    slug: 'lumiere',
    title: 'Lumière Salon',
    type: 'Beauty salon with booking',
    summary:
      'A salon site built around one goal: getting appointments. Services for hair, facials, nails and massage, then a booking request form.',
    tech: ['HTML', 'CSS', 'JavaScript'],
    href: '/portfolio-projects/05-beauty-salon-booking/index.html',
  },
  {
    slug: 'nova-chen',
    title: 'Nova Chen',
    type: 'Personal brand portfolio',
    summary:
      'A creative director who wants the work to speak first. Selected projects, an about section and a clear way to get in touch.',
    tech: ['HTML', 'CSS', 'JavaScript'],
    href: '/portfolio-projects/03-personal-brand-portfolio/index.html',
  },
  {
    slug: 'flowbase',
    title: 'Flowbase',
    type: 'SaaS landing page',
    summary:
      'A project tool that has to explain itself in seconds. Features, pricing plans and a dark, product-style design.',
    tech: ['HTML', 'CSS', 'JavaScript'],
    href: '/portfolio-projects/04-product-landing-page/index.html',
  },
  {
    slug: 'aether-pro',
    title: 'Aether Pro',
    type: 'Online store product page',
    summary:
      'A product page for wireless headphones, with a photo gallery, colour picker, quantity and a working add-to-cart counter.',
    tech: ['HTML', 'CSS', 'JavaScript'],
    href: '/portfolio-projects/06-ecommerce-product-page/index.html',
  },
  {
    slug: 'northline',
    title: 'Northline Studio',
    type: 'Agency website',
    summary:
      'A creative agency that sells on taste. Bold dark design with featured work, services and a contact section.',
    tech: ['HTML', 'CSS', 'JavaScript'],
    href: '/portfolio-projects/07-agency-landing/index.html',
  },
  {
    slug: 'design-forward',
    title: 'Design Forward 2026',
    type: 'Event page',
    summary:
      'A design conference that needs tickets sold. A live countdown, the schedule and a ticket section.',
    tech: ['HTML', 'CSS', 'JavaScript'],
    href: '/portfolio-projects/08-event-landing/index.html',
  },
].map((p) => ({ ...p, kind: 'sample', image: cover(p.slug) }))

export const ownProjects = [
  {
    slug: 'lien',
    title: 'Lien',
    type: 'Mobile and desktop app',
    summary:
      'Shared widgets for couples, friends and family: mood, notes, a countdown, photos and more, synced live between phones and computers.',
    tech: ['React', 'TypeScript', 'Socket.io', 'Capacitor'],
  },
  {
    slug: 'quiet-bloom',
    title: 'The Quiet Bloom',
    type: 'Blog and admin dashboard',
    summary:
      'A personal hub with a blog, creative journal and coding log, plus an admin dashboard for posts, categories, likes, views and subscribers.',
    tech: ['Next.js', 'TypeScript', 'Tailwind', 'SQLite'],
  },
  {
    slug: 'fermia',
    title: 'Fermia',
    type: 'Smart hardware project',
    summary:
      'A small lab that runs fermentation on its own: it holds the temperature, watches water and air, opens with a badge or voice, and has a web dashboard.',
    tech: ['Arduino', 'Raspberry Pi', 'Python', 'C++'],
  },
  {
    slug: 'rose-safran',
    title: 'Rose & Safran',
    type: 'Recipe journal',
    summary:
      'A scrapbook-style journal of 122 Moroccan recipes, with a script that rebuilds the site and an editable Canva version from one recipe list.',
    tech: ['JavaScript', 'Python', 'HTML', 'CSS'],
  },
  {
    slug: 'elden-archives',
    title: 'The Elden Ring Archives',
    type: 'Fan-made knowledge archive',
    summary:
      'A lore and completionist archive for a video game, with pages you can edit and save from the browser through a small local server.',
    tech: ['JavaScript', 'Python', 'HTML', 'CSS'],
  },
].map((p) => ({ ...p, kind: 'own', image: cover(p.slug) }))

export const projects = [...sampleWork, ...ownProjects]

// Shown on the home page; the Work page shows everything.
export const featuredProjects = [
  sampleWork[0], // Brasa
  sampleWork[2], // Lumière Salon
  ownProjects[0], // Lien
]

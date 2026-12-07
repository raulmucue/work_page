// Data file containing service information
// Useful when data needs to be reused across multiple pages

export const SERVICES = [
  {
    id: 'mixing',
    title: 'Mixing',
    description: 'Perfect balance of frequencies, panning, and dynamics',
    icon: '',
    features: [
      'Balanced mix',
      'Effects and processing',
      'Reference mastering',
      'Professional automation',
      'Stereo mix'
    ]
  },
  {
    id: 'mastering',
    title: 'Mastering',
    description: 'Prepare your music for any platform',
    icon: '',
    features: [
      'Sound optimization',
      'Peak limiting',
      'Multi-format delivery',
      'Streaming optimization',
      'Reference mastering'
    ]
  },
  {
    id: 'recording',
    title: 'Recording',
    description: 'Recording of vocals, instruments, and ideas',
    icon: '',
    features: [
      'Professional recording',
      'Editing and comping',
      'Arrangement production',
      'Creative consulting',
      'Remote sessions'
    ]
  }
];

export const PORTFOLIO_PROJECTS = [
  {
    id: 1,
    title: 'Indie Dreams',
    category: 'Mixing & Mastering',
    image: '/portfolio/project-1.jpg',
    description: 'Mixing and mastering for an indie pop EP',
    artist: 'Dream Band',
    genre: 'Indie Pop',
    duration: '18 minutes'
  },
  {
    id: 2,
    title: 'Electronic Vibes',
    category: 'Mixing',
    image: '/portfolio/project-2.jpg',
    description: 'Full electronic music album',
    artist: 'Synth Wave',
    genre: 'Electronic',
    duration: '45 minutes'
  }
  // Add more projects here
];

export const SOCIAL_LINKS = [
  { name: 'Instagram', url: '#' },
  { name: 'SoundCloud', url: '#' },
  { name: 'Spotify', url: '#' },
  { name: 'YouTube', url: '#' }
];

export const CONTACT_INFO = {
  email: 'hello@example.com',
  phone: '+1 (234) 567-890',
  location: 'Your City, Country',
  hours: {
    weekdays: '10:00 - 18:00',
    saturday: '10:00 - 14:00',
    sunday: 'Closed'
  }
};

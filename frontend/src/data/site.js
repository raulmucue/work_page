---
// Data file con información de servicios
// Útil para cuando necesites reutilizar datos en múltiples páginas

export const SERVICES = [
  {
    id: 'mixing',
    title: 'Mixing',
    description: 'Balance perfecto de frecuencias, panning y dinámicas',
    icon: '🎚️',
    features: [
      'Mezcla equilibrada',
      'Efectos y procesamiento',
      'Master reference',
      'Automatización profesional',
      'Mezcla estéreo'
    ]
  },
  {
    id: 'mastering',
    title: 'Mastering',
    description: 'Prepara tu música para cualquier plataforma',
    icon: '🎯',
    features: [
      'Optimización de sonido',
      'Limitación de picos',
      'Entrega multiformat',
      'Optimización streaming',
      'Reference mastering'
    ]
  },
  {
    id: 'recording',
    title: 'Interpretación',
    description: 'Grabación de voces, instrumentos e ideas',
    icon: '🎤',
    features: [
      'Grabación profesional',
      'Edición y comping',
      'Producción de arreglos',
      'Consultoría creativa',
      'Sesiones remotas'
    ]
  }
];

export const PORTFOLIO_PROJECTS = [
  {
    id: 1,
    title: 'Indie Dreams',
    category: 'Mixing & Mastering',
    image: '/portfolio/project-1.jpg',
    description: 'Mezcla y masterización de EP indie pop',
    artist: 'Dream Band',
    genre: 'Indie Pop',
    duration: '18 minutos'
  },
  {
    id: 2,
    title: 'Electronic Vibes',
    category: 'Mixing',
    image: '/portfolio/project-2.jpg',
    description: 'Álbum completo de música electrónica',
    artist: 'Synth Wave',
    genre: 'Electronic',
    duration: '45 minutos'
  }
  // Agregar más proyectos aquí
];

export const SOCIAL_LINKS = [
  { name: 'Instagram', url: '#', icon: '📷' },
  { name: 'SoundCloud', url: '#', icon: '🎵' },
  { name: 'Spotify', url: '#', icon: '🎧' },
  { name: 'YouTube', url: '#', icon: '▶️' }
];

export const CONTACT_INFO = {
  email: 'hello@example.com',
  phone: '+1 (234) 567-890',
  location: 'Tu Ciudad, País',
  hours: {
    weekdays: '10:00 - 18:00',
    saturday: '10:00 - 14:00',
    sunday: 'Cerrado'
  }
};

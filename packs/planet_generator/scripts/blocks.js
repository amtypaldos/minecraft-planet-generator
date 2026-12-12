// Blocks offered in the planet form. No Minecraft imports, so Node can test it.
// No gravity blocks (sand, gravel, concrete powder): a hollow sphere would collapse.
const COLORS = [
  'white', 'orange', 'magenta', 'light_blue', 'yellow', 'lime', 'pink', 'gray',
  'light_gray', 'cyan', 'purple', 'blue', 'brown', 'green', 'red', 'black',
];

export const BLOCK_CHOICES = [
  ...COLORS.map(color => `${color}_wool`),
  ...COLORS.map(color => `${color}_concrete`),
  'stone', 'sandstone', 'red_sandstone', 'netherrack', 'glowstone', 'obsidian',
  'dirt', 'grass_block', 'snow', 'ice', 'blue_ice', 'quartz_block', 'calcite',
  'amethyst_block', 'copper_block',
];

// The planet's own block goes first, so submitting the form unchanged uses it.
export function blockOptions(defaultBlock) {
  return [defaultBlock, ...BLOCK_CHOICES.filter(block => block !== defaultBlock)];
}

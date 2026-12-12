import test from 'node:test';
import assert from 'node:assert/strict';
import { BLOCK_CHOICES, blockOptions } from '../planet_generator/scripts/blocks.js';

test('default comes first and appears once', () => {
  const o = blockOptions('red_wool');
  assert.equal(o[0], 'red_wool');
  assert.equal(o.filter(b => b === 'red_wool').length, 1);
  assert.equal(o.length, BLOCK_CHOICES.length);
});

test('a default outside the list is kept', () => {
  const o = blockOptions('crying_obsidian');
  assert.equal(o[0], 'crying_obsidian');
  assert.equal(o.length, BLOCK_CHOICES.length + 1);
});

test('no gravity blocks', () => {
  assert.ok(!BLOCK_CHOICES.some(b => b === 'sand' || b === 'gravel' || b.endsWith('_powder')));
});

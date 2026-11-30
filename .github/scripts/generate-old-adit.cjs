const assert = require('node:assert/strict')
const fs = require('node:fs')
const { gzipSync } = require('node:zlib')

const byte = number => Buffer.from([number])
function int(number) {
  const bytes = Buffer.alloc(4)
  bytes.writeInt32BE(number)
  return bytes
}
function double(number) {
  const bytes = Buffer.alloc(8)
  bytes.writeDoubleBE(number)
  return bytes
}
function string(value) {
  const bytes = Buffer.from(value, 'utf8')
  assert(bytes.length <= 65535)
  const length = Buffer.alloc(2)
  length.writeUInt16BE(bytes.length)
  return Buffer.concat([length, bytes])
}
const named = (type, name, value) => Buffer.concat([byte(type), string(name), value])
const compound = entries => Buffer.concat([...entries, byte(0)])
const list = (type, entries) => Buffer.concat([byte(type), int(entries.length), ...entries])

const size = [13, 13, 16]
const states = []
const blocks = new Map()

function place(x, y, z, id, properties = {}, nbt) {
  const pos = [x, y, z]
  assert(pos.every((axis, i) => axis >= 0 && axis < size[i]))
  const name = 'minecraft:' + id
  const key = JSON.stringify([name, properties])
  let state = states.findIndex(entry => entry.key === key)
  if (state < 0) {
    state = states.length
    states.push({ key, name, properties })
  }
  blocks.set(pos.join(','), { pos, state, nbt })
}

function room(x0, x1, z0, z1) {
  for (let x = x0; x <= x1; x++) {
    for (let z = z0; z <= z1; z++) {
      for (let y = 0; y <= 4; y++) {
        const shell = y === 0 || y === 4 || x === x0 || x === x1 || z === z0 || z === z1
        place(x, y, z, shell ? 'stone' : 'air')
      }
    }
  }
}

// The entrance and the main gallery lie outside the square marked chamber.
room(2, 6, 2, 15)
room(6, 12, 6, 12)
for (let y = 1; y <= 2; y++) place(6, y, 9, 'air')
place(4, 1, 5, 'torch')
place(4, 1, 12, 'torch')

// The ladder shaft reaches the world surface. The west wall supports the ladder.
for (let y = 1; y <= 11; y++) {
  place(2, y, 3, 'stone')
  place(3, y, 3, 'ladder', { facing: 'east', waterlogged: 'false' })
}
place(3, 12, 3, 'air')

// A removable plug separates the ventilating shaft from the chamber.
place(9, 4, 9, 'andesite')
for (let y = 5; y <= 11; y++) place(9, y, 9, 'air')
place(9, 12, 9, 'iron_bars')

const signs = compound([
  named(9, 'messages', list(8, ['Boczna odnoga', 'Zle powietrze', 'Otworz wywietrznik', 'pod andezytem'].map(
    text => string(JSON.stringify({ text }))
  )))
])
place(5, 2, 8, 'spruce_wall_sign', { facing: 'west', waterlogged: 'false' }, [
  named(8, 'id', string('minecraft:sign')),
  named(10, 'front_text', signs)
])
place(10, 1, 10, 'chest', { facing: 'north', type: 'single', waterlogged: 'false' }, [
  named(8, 'id', string('minecraft:chest')),
  named(8, 'LootTable', string('minecraft:chests/abandoned_mineshaft'))
])

const palette = states.map(({ name, properties }) => {
  const entries = [named(8, 'Name', string(name))]
  if (Object.keys(properties).length) {
    entries.push(named(10, 'Properties', compound(
      Object.entries(properties).map(([key, value]) => named(8, key, string(value)))
    )))
  }
  return compound(entries)
})
const entries = [...blocks.values()].map(({ pos, state, nbt }) => compound([
  named(9, 'pos', list(3, pos.map(int))),
  named(3, 'state', int(state)),
  ...(nbt ? [named(10, 'nbt', compound(nbt))] : [])
]))
const marker = compound([
  named(9, 'pos', list(6, [9.5, 1, 9.5].map(double))),
  named(9, 'blockPos', list(3, [9, 1, 9].map(int))),
  named(10, 'nbt', compound([
    named(8, 'id', string('minecraft:marker')),
    named(9, 'Tags', list(8, [string('awr_bad_air')]))
  ]))
])
const result = named(10, '', compound([
  named(3, 'DataVersion', int(3465)),
  named(9, 'size', list(3, size.map(int))),
  named(9, 'palette', list(10, palette)),
  named(9, 'blocks', list(10, entries)),
  named(9, 'entities', list(10, [marker]))
]))
const archive = gzipSync(result)
if (process.argv[2]) fs.writeFileSync(process.argv[2], archive)
else process.stdout.write(archive.toString('base64'))

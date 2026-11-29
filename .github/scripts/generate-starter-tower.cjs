const { gzipSync } = require('node:zlib')
const { writeFileSync } = require('node:fs')

const byte = value => Buffer.from([value])
const short = value => {
  const bytes = Buffer.alloc(2)
  bytes.writeUInt16BE(value)
  return bytes
}
const integer = value => {
  const bytes = Buffer.alloc(4)
  bytes.writeInt32BE(value)
  return bytes
}
const string = value => {
  const bytes = Buffer.from(value)
  return Buffer.concat([short(bytes.length), bytes])
}
const named = (type, name, value) => Buffer.concat([byte(type), string(name), value])
const compound = entries => Buffer.concat([...entries, byte(0)])
const list = (type, entries) => Buffer.concat([byte(type), integer(entries.length), ...entries])

const palette = [
  ['cobblestone'], ['spruce_planks'], ['spruce_log', { axis: 'y' }],
  ['spruce_fence'], ['glass_pane'], ['ladder', { facing: 'north', waterlogged: 'false' }],
  ['barrel', { facing: 'up', open: 'false' }], ['torch']
]
const blocks = []
const block = (x, y, z, state, nbt) => {
  const tags = [
    named(9, 'pos', list(3, [x, y, z].map(integer))),
    named(3, 'state', integer(state))
  ]
  if (nbt) tags.push(named(10, 'nbt', nbt))
  blocks.push(compound(tags))
}

for (let x = 0; x < 7; x++) {
  for (let z = 0; z < 7; z++) {
    block(x, 0, z, 0)
    if (x !== 3 || z !== 4) block(x, 5, z, 1)
    block(x, 9, z, 1)
    if (x === 0 || x === 6 || z === 0 || z === 6) {
      const corner = (x === 0 || x === 6) && (z === 0 || z === 6)
      for (let y = 1; y <= 8; y++) {
        if (y === 5 || (x === 3 && z === 0 && y <= 2)) continue
        const window = y === 7 && ((x === 3 && z === 0) || (z === 3 && (x === 0 || x === 6)))
        block(x, y, z, corner ? 2 : window ? 4 : 1)
      }
    }
  }
}
for (let y = 1; y <= 6; y++) {
  if (y !== 5) block(3, y, 5, 2)
  block(3, y, 4, 5)
}
block(2, 6, 4, 3)
block(4, 6, 4, 3)
block(1, 6, 1, 7)

const supplies = [['bread', 3], ['charcoal', 4], ['stick', 4]]
const inventory = supplies.map(([id, count], slot) => compound([
  named(1, 'Slot', byte(slot)),
  named(8, 'id', string('minecraft:' + id)),
  named(1, 'Count', byte(count))
]))
block(5, 6, 1, 6, compound([
  named(8, 'id', string('minecraft:barrel')),
  named(9, 'Items', list(10, inventory))
]))

const states = palette.map(([id, properties]) => {
  const fields = [named(8, 'Name', string('minecraft:' + id))]
  if (properties) {
    fields.push(named(10, 'Properties', compound(
      Object.entries(properties).map(([key, value]) => named(8, key, string(value)))
    )))
  }
  return compound(fields)
})

const structure = named(10, '', compound([
  named(3, 'DataVersion', integer(3465)),
  named(9, 'size', list(3, [7, 10, 7].map(integer))),
  named(9, 'palette', list(10, states)),
  named(9, 'blocks', list(10, blocks)),
  named(9, 'entities', list(10, []))
]))
const compressed = gzipSync(structure)
if (process.argv[2]) writeFileSync(process.argv[2], compressed)
else process.stdout.write(compressed.toString('base64'))

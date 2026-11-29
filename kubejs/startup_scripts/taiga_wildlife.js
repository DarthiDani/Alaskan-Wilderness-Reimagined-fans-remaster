// React to Forge target changes and kills. No per-tick entity searches.
const wolverine = 'cnc:wolverine'
const grizzly = 'alexsmobs:grizzly_bear'
const killPrefix = 'awr_wolverine_kill_'
const warningPrefix = 'awr_bear_warning_'

function squaredDistance(entity, x, y, z) {
  const dx = entity.x - x
  const dy = entity.y - y
  const dz = entity.z - z
  return dx * dx + dy * dy + dz * dz
}

ForgeEvents.onEvent('net.minecraftforge.event.entity.living.LivingDeathEvent', event => {
  const hunter = event.getSource().getEntity()
  if (!hunter || hunter.type !== wolverine) return
  const prey = event.getEntity()
  if (prey.isPlayer()) return

  const data = hunter.getPersistentData()
  data.putLong(killPrefix + 'until', hunter.level.getGameTime() + 600)
  data.putDouble(killPrefix + 'x', prey.x)
  data.putDouble(killPrefix + 'y', prey.y)
  data.putDouble(killPrefix + 'z', prey.z)
})

ForgeEvents.onEvent('net.minecraftforge.event.entity.living.LivingChangeTargetEvent', event => {
  const animal = event.getEntity()
  if (animal.type !== wolverine && animal.type !== grizzly) return
  const player = event.getNewTarget()
  if (!player || !player.isPlayer()) return

  const attacker = animal.getLastHurtByMob()
  if (attacker && attacker.getUUID().equals(player.getUUID())) return

  const now = animal.level.getGameTime()
  const data = animal.getPersistentData()

  if (animal.type === wolverine) {
    const x = data.getDouble(killPrefix + 'x')
    const y = data.getDouble(killPrefix + 'y')
    const z = data.getDouble(killPrefix + 'z')
    const defending = data.getLong(killPrefix + 'until') > now &&
      squaredDistance(animal, x, y, z) <= 64 &&
      squaredDistance(player, x, y, z) <= 25
    if (!defending) event.setCanceled(true)
    return
  }

  const distance = squaredDistance(animal, player.x, player.y, player.z)
  if (distance > 64) {
    data.remove(warningPrefix + 'target')
    event.setCanceled(true)
    return
  }

  const uuid = String(player.getUUID())
  const warnedAt = data.getLong(warningPrefix + 'time')
  const samePlayer = data.getString(warningPrefix + 'target') === uuid
  if (samePlayer && now >= warnedAt + 40 && now < warnedAt + 100 && distance <= 25) return

  if (!samePlayer || now >= warnedAt + 100) {
    data.putString(warningPrefix + 'target', uuid)
    data.putLong(warningPrefix + 'time', now)
    player.tell('Niedźwiedź warczy. Wycofaj się powoli.')
  }
  event.setCanceled(true)
})

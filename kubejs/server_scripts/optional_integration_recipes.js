// Skip optional integration recipes when their serializer or ingredient is unavailable.
ServerEvents.highPriorityData(event => {
  const skippedRecipe = JSON.stringify({
    type: 'forge:conditional',
    'forge:conditions': [{ type: 'forge:false' }],
    recipes: []
  })

  if (Platform.isLoaded('farmersrespite') && !Platform.isLoaded('create')) {
    const drinks = [
      'apple_cider', 'black_tea', 'coffee', 'dandelion_tea',
      'gamblers_tea', 'green_tea', 'hot_cocoa', 'long_apple_cider',
      'long_black_tea', 'long_coffee', 'long_dandelion_tea', 'long_gamblers_tea',
      'long_green_tea', 'long_purulent_tea', 'long_rose_hip_tea', 'long_yellow_tea',
      'melon_juice', 'purulent_tea', 'rose_hip_tea', 'strong_apple_cider',
      'strong_black_tea', 'strong_coffee', 'strong_gamblers_tea', 'strong_green_tea',
      'strong_hot_cocoa', 'strong_melon_juice', 'strong_purulent_tea', 'strong_rose_hip_tea',
      'strong_yellow_tea', 'water_cup', 'yellow_tea'
    ]

    for (const operation of ['emptying', 'filling']) {
      for (const drink of drinks) {
        event.add(`farmersrespite:recipes/${operation}/${drink}.json`, skippedRecipe)
      }
    }
  }

  if (Platform.isLoaded('immersive_weathering')) {
    const fruits = ['apple', 'apricot', 'banana', 'cherry', 'mango', 'olive', 'orange', 'pear', 'plum']
    for (const fruit of fruits) {
      if (!Item.exists(`simplefarming:${fruit}_leaves`)) {
        event.add(`immersive_weathering:recipes/simplefarming/${fruit}_leaf_pile.json`, skippedRecipe)
      }
    }
  }
})

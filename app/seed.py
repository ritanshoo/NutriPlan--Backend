"""
Seed script for NutriPlan meal plans.
Populates 14 documents (7 days x 2 modes) into the meal_plans collection.
Idempotent: uses upsert keyed on {mode, day}.

Run: cd nutriplan-backend && source venv/bin/activate && python -m app.seed
"""

import asyncio
from app.database import meal_plans_collection, Database

GYM_PLAN = {
    "monday": {
        "meals": {
            "breakfast": {
                "title": "Ragi Dosa + Egg Whites",
                "items": "Ragi dosa (2), 3 egg whites, green chutney",
                "portions": "2 dosas, 3 egg whites, 1 tbsp chutney",
                "calories": 420, "protein": 28, "carbs": 52, "fat": 12
            },
            "lunch": {
                "title": "Brown Rice + Dal + Chicken Curry",
                "items": "Brown rice (1 cup), dal (1 cup), chicken curry (150g), salad",
                "portions": "1 cup rice, 1 cup dal, 150g chicken, 1 bowl salad",
                "calories": 720, "protein": 52, "carbs": 78, "fat": 18
            },
            "snack": {
                "title": "Almonds + Banana",
                "items": "Handful of almonds (10), 1 banana",
                "portions": "10 almonds, 1 medium banana",
                "calories": 220, "protein": 6, "carbs": 30, "fat": 10
            },
            "dinner": {
                "title": "Jowar Roti + Palak Paneer",
                "items": "Jowar roti (2), palak paneer (150g), cucumber raita",
                "portions": "2 rotis, 150g paneer curry, 1 bowl raita",
                "calories": 640, "protein": 44, "carbs": 52, "fat": 22
            }
        },
        "total_calories": 2000, "total_protein": 130
    },
    "tuesday": {
        "meals": {
            "breakfast": {
                "title": "Moong Dal Chilla + Paneer Bhurji",
                "items": "Moong dal chilla (2), paneer bhurji (100g), mint chutney",
                "portions": "2 chillas, 100g paneer bhurji, 1 tbsp chutney",
                "calories": 450, "protein": 32, "carbs": 40, "fat": 18
            },
            "lunch": {
                "title": "Quinoa Pulao + Rajma + Boiled Eggs",
                "items": "Quinoa pulao (1 cup), rajma (1 cup), boiled egg (2), salad",
                "portions": "1 cup quinoa, 1 cup rajma, 2 eggs, 1 bowl salad",
                "calories": 740, "protein": 48, "carbs": 82, "fat": 20
            },
            "snack": {
                "title": "Roasted Chana + Buttermilk",
                "items": "Roasted chana (50g), buttermilk",
                "portions": "50g chana, 1 glass buttermilk",
                "calories": 230, "protein": 14, "carbs": 32, "fat": 5
            },
            "dinner": {
                "title": "Bajra Roti + Chicken Tikka",
                "items": "Bajra roti (2), chicken breast tikka (150g), mixed veg",
                "portions": "2 rotis, 150g chicken, 1 bowl mixed veg",
                "calories": 630, "protein": 41, "carbs": 58, "fat": 20
            }
        },
        "total_calories": 2050, "total_protein": 135
    },
    "wednesday": {
        "meals": {
            "breakfast": {
                "title": "Oats Upma + Boiled Eggs",
                "items": "Oats upma (1 bowl), 2 boiled eggs, black coffee",
                "portions": "1 bowl upma, 2 eggs, 1 cup coffee",
                "calories": 400, "protein": 22, "carbs": 48, "fat": 14
            },
            "lunch": {
                "title": "Foxtail Millet Rice + Sambar + Grilled Chicken",
                "items": "Foxtail millet rice (1 cup), sambar (1 cup), grilled chicken (150g), curd",
                "portions": "1 cup millet, 1 cup sambar, 150g chicken, 1 bowl curd",
                "calories": 710, "protein": 50, "carbs": 72, "fat": 18
            },
            "snack": {
                "title": "PB Toast + Apple",
                "items": "Peanut butter (1 tbsp) on multigrain toast, apple",
                "portions": "1 toast, 1 tbsp PB, 1 apple",
                "calories": 240, "protein": 8, "carbs": 30, "fat": 11
            },
            "dinner": {
                "title": "Ragi Roti + Egg Curry",
                "items": "Ragi roti (2), egg curry (3 eggs), stir-fried veggies",
                "portions": "2 rotis, 3-egg curry, 1 bowl veggies",
                "calories": 600, "protein": 45, "carbs": 50, "fat": 20
            }
        },
        "total_calories": 1950, "total_protein": 125
    },
    "thursday": {
        "meals": {
            "breakfast": {
                "title": "Besan Chilla + Sprouts Salad",
                "items": "Besan chilla (2), sprouted moong salad, 2 egg whites",
                "portions": "2 chillas, 1 bowl sprouts, 2 egg whites",
                "calories": 380, "protein": 26, "carbs": 42, "fat": 12
            },
            "lunch": {
                "title": "Jowar Rice + Chole + Paneer Tikka",
                "items": "Jowar rice (1 cup), chole (1 cup), paneer tikka (100g), salad",
                "portions": "1 cup rice, 1 cup chole, 100g paneer, 1 bowl salad",
                "calories": 730, "protein": 42, "carbs": 82, "fat": 22
            },
            "snack": {
                "title": "Mixed Nuts + Orange",
                "items": "Mixed nuts (30g), 1 orange",
                "portions": "30g nuts, 1 medium orange",
                "calories": 230, "protein": 7, "carbs": 24, "fat": 13
            },
            "dinner": {
                "title": "Quinoa Khichdi + Chicken Keema",
                "items": "Quinoa khichdi (1 bowl), chicken keema (150g), raita",
                "portions": "1 bowl khichdi, 150g keema, 1 bowl raita",
                "calories": 660, "protein": 55, "carbs": 56, "fat": 18
            }
        },
        "total_calories": 2000, "total_protein": 130
    },
    "friday": {
        "meals": {
            "breakfast": {
                "title": "Poha with Peanuts + Boiled Eggs",
                "items": "Poha with peanuts (1 bowl), boiled eggs (2), green tea",
                "portions": "1 bowl poha, 2 eggs, 1 cup green tea",
                "calories": 420, "protein": 20, "carbs": 52, "fat": 15
            },
            "lunch": {
                "title": "Bajra Roti + Dal Makhani + Grilled Chicken",
                "items": "Bajra roti (2), dal makhani (1 cup), grilled chicken (150g), onion salad",
                "portions": "2 rotis, 1 cup dal, 150g chicken, salad",
                "calories": 720, "protein": 52, "carbs": 72, "fat": 20
            },
            "snack": {
                "title": "Yogurt + Flaxseeds + Walnuts",
                "items": "Yogurt (200ml), flaxseeds (1 tbsp), walnuts (5)",
                "portions": "200ml yogurt, 1 tbsp flax, 5 walnuts",
                "calories": 230, "protein": 10, "carbs": 18, "fat": 14
            },
            "dinner": {
                "title": "Ragi Dosa + Egg Bhurji",
                "items": "Ragi dosa (2), egg bhurji (3 eggs), mixed veg curry",
                "portions": "2 dosas, 3-egg bhurji, 1 bowl veg curry",
                "calories": 630, "protein": 46, "carbs": 52, "fat": 18
            }
        },
        "total_calories": 2000, "total_protein": 128
    },
    "saturday": {
        "meals": {
            "breakfast": {
                "title": "Ragi Idli + Sambar",
                "items": "Idli (3, ragi batter), sambar, coconut chutney, 2 egg whites",
                "portions": "3 idlis, 1 bowl sambar, 2 tbsp chutney, 2 egg whites",
                "calories": 420, "protein": 24, "carbs": 58, "fat": 10
            },
            "lunch": {
                "title": "Brown Rice + Chicken Curry + Dal",
                "items": "Brown rice (1 cup), chicken curry (150g), dal, salad",
                "portions": "1 cup rice, 150g chicken, 1 cup dal, 1 bowl salad",
                "calories": 740, "protein": 52, "carbs": 78, "fat": 20
            },
            "snack": {
                "title": "Protein Smoothie",
                "items": "Banana, peanut butter, curd, oats",
                "portions": "1 banana, 1 tbsp PB, 200ml curd, 2 tbsp oats",
                "calories": 300, "protein": 14, "carbs": 40, "fat": 10
            },
            "dinner": {
                "title": "Jowar Roti + Paneer Bhurji + Palak Dal",
                "items": "Jowar roti (2), paneer bhurji (150g), palak dal",
                "portions": "2 rotis, 150g paneer, 1 bowl palak dal",
                "calories": 640, "protein": 45, "carbs": 50, "fat": 22
            }
        },
        "total_calories": 2100, "total_protein": 135
    },
    "sunday": {
        "meals": {
            "breakfast": {
                "title": "Multigrain Paratha + Curd + Eggs",
                "items": "Multigrain paratha (2), curd, pickle, 2 boiled eggs",
                "portions": "2 parathas, 1 bowl curd, pickle, 2 eggs",
                "calories": 500, "protein": 26, "carbs": 56, "fat": 18
            },
            "lunch": {
                "title": "Quinoa Biryani + Chicken",
                "items": "Quinoa biryani (1 bowl), chicken (150g), raita, salad",
                "portions": "1 bowl biryani, 150g chicken, raita, salad",
                "calories": 720, "protein": 50, "carbs": 76, "fat": 20
            },
            "snack": {
                "title": "Sweet Potato + Green Tea + Almonds",
                "items": "Sweet potato (1 boiled), green tea, handful almonds",
                "portions": "1 medium sweet potato, 1 cup tea, 8 almonds",
                "calories": 240, "protein": 6, "carbs": 36, "fat": 8
            },
            "dinner": {
                "title": "Bajra Roti + Dal Tadka + Egg Curry",
                "items": "Bajra roti (2), dal tadka, egg curry (2 eggs), veg",
                "portions": "2 rotis, 1 bowl dal, 2-egg curry, 1 bowl veg",
                "calories": 590, "protein": 48, "carbs": 56, "fat": 16
            }
        },
        "total_calories": 2050, "total_protein": 130
    }
}

NO_GYM_PLAN = {
    "monday": {
        "meals": {
            "breakfast": {
                "title": "Ragi Dosa + Boiled Egg",
                "items": "Ragi dosa (2), green chutney, 1 boiled egg",
                "portions": "2 dosas, 1 tbsp chutney, 1 egg",
                "calories": 380, "protein": 18, "carbs": 50, "fat": 12
            },
            "lunch": {
                "title": "Brown Rice + Dal + Mixed Veg",
                "items": "Brown rice (3/4 cup), dal (1 cup), mixed veg, salad",
                "portions": "3/4 cup rice, 1 cup dal, 1 bowl veg, salad",
                "calories": 520, "protein": 22, "carbs": 72, "fat": 12
            },
            "snack": {
                "title": "Almonds + Seasonal Fruit",
                "items": "Handful of almonds (8), 1 seasonal fruit",
                "portions": "8 almonds, 1 fruit",
                "calories": 180, "protein": 5, "carbs": 22, "fat": 9
            },
            "dinner": {
                "title": "Jowar Roti + Lauki Sabzi",
                "items": "Jowar roti (1.5), lauki sabzi, cucumber raita",
                "portions": "1.5 rotis, 1 bowl sabzi, 1 bowl raita",
                "calories": 520, "protein": 30, "carbs": 58, "fat": 14
            }
        },
        "total_calories": 1600, "total_protein": 75
    },
    "tuesday": {
        "meals": {
            "breakfast": {
                "title": "Moong Dal Chilla + Curd",
                "items": "Moong dal chilla (2), mint chutney, curd (100ml)",
                "portions": "2 chillas, 1 tbsp chutney, 100ml curd",
                "calories": 350, "protein": 20, "carbs": 40, "fat": 12
            },
            "lunch": {
                "title": "Quinoa Pulao + Rajma",
                "items": "Quinoa pulao (3/4 cup), rajma (1 cup), salad",
                "portions": "3/4 cup quinoa, 1 cup rajma, 1 bowl salad",
                "calories": 520, "protein": 22, "carbs": 74, "fat": 12
            },
            "snack": {
                "title": "Roasted Chana + Buttermilk",
                "items": "Roasted chana (30g), buttermilk",
                "portions": "30g chana, 1 glass buttermilk",
                "calories": 160, "protein": 10, "carbs": 22, "fat": 3
            },
            "dinner": {
                "title": "Bajra Roti + Paneer Sabzi + Dal",
                "items": "Bajra roti (1.5), paneer sabzi (80g), dal",
                "portions": "1.5 rotis, 80g paneer, 1 bowl dal",
                "calories": 520, "protein": 18, "carbs": 52, "fat": 18
            }
        },
        "total_calories": 1550, "total_protein": 70
    },
    "wednesday": {
        "meals": {
            "breakfast": {
                "title": "Oats Upma + Boiled Egg",
                "items": "Oats upma (1 bowl), 1 boiled egg, green tea",
                "portions": "1 bowl upma, 1 egg, 1 cup green tea",
                "calories": 340, "protein": 14, "carbs": 44, "fat": 12
            },
            "lunch": {
                "title": "Foxtail Millet Rice + Sambar + Curd",
                "items": "Foxtail millet rice (3/4 cup), sambar (1 cup), curd, salad",
                "portions": "3/4 cup millet, 1 cup sambar, 1 bowl curd, salad",
                "calories": 500, "protein": 20, "carbs": 68, "fat": 14
            },
            "snack": {
                "title": "Banana + Peanut Butter",
                "items": "1 banana, peanut butter (1 tsp)",
                "portions": "1 banana, 1 tsp PB",
                "calories": 180, "protein": 4, "carbs": 28, "fat": 6
            },
            "dinner": {
                "title": "Ragi Roti + Egg Curry + Veggies",
                "items": "Ragi roti (1.5), egg curry (2 eggs), stir-fried veggies",
                "portions": "1.5 rotis, 2-egg curry, 1 bowl veggies",
                "calories": 530, "protein": 34, "carbs": 46, "fat": 18
            }
        },
        "total_calories": 1550, "total_protein": 72
    },
    "thursday": {
        "meals": {
            "breakfast": {
                "title": "Besan Chilla + Sprouts Salad",
                "items": "Besan chilla (2), sprouted moong salad",
                "portions": "2 chillas, 1 bowl sprouts",
                "calories": 320, "protein": 18, "carbs": 38, "fat": 10
            },
            "lunch": {
                "title": "Jowar Rice + Chole + Curd",
                "items": "Jowar rice (3/4 cup), chole (1 cup), salad, curd",
                "portions": "3/4 cup rice, 1 cup chole, salad, 1 bowl curd",
                "calories": 520, "protein": 20, "carbs": 72, "fat": 14
            },
            "snack": {
                "title": "Mixed Nuts + Orange",
                "items": "Mixed nuts (20g), 1 orange",
                "portions": "20g nuts, 1 medium orange",
                "calories": 180, "protein": 5, "carbs": 20, "fat": 10
            },
            "dinner": {
                "title": "Quinoa Khichdi + Paneer",
                "items": "Quinoa khichdi (1 bowl), paneer (80g), raita",
                "portions": "1 bowl khichdi, 80g paneer, 1 bowl raita",
                "calories": 480, "protein": 25, "carbs": 50, "fat": 16
            }
        },
        "total_calories": 1500, "total_protein": 68
    },
    "friday": {
        "meals": {
            "breakfast": {
                "title": "Poha with Peanuts + Boiled Egg",
                "items": "Poha with peanuts (1 bowl), 1 boiled egg, green tea",
                "portions": "1 bowl poha, 1 egg, 1 cup green tea",
                "calories": 370, "protein": 14, "carbs": 48, "fat": 13
            },
            "lunch": {
                "title": "Bajra Roti + Dal + Chicken Curry",
                "items": "Bajra roti (1.5), dal (1 cup), chicken curry (100g), salad",
                "portions": "1.5 rotis, 1 cup dal, 100g chicken, salad",
                "calories": 560, "protein": 36, "carbs": 56, "fat": 16
            },
            "snack": {
                "title": "Yogurt + Flaxseeds",
                "items": "Yogurt (150ml), flaxseeds (1 tsp)",
                "portions": "150ml yogurt, 1 tsp flaxseeds",
                "calories": 130, "protein": 6, "carbs": 14, "fat": 5
            },
            "dinner": {
                "title": "Ragi Dosa + Egg Bhurji + Veg",
                "items": "Ragi dosa (2), egg bhurji (2 eggs), mixed veg",
                "portions": "2 dosas, 2-egg bhurji, 1 bowl veg",
                "calories": 540, "protein": 22, "carbs": 50, "fat": 16
            }
        },
        "total_calories": 1600, "total_protein": 78
    },
    "saturday": {
        "meals": {
            "breakfast": {
                "title": "Ragi Idli + Sambar",
                "items": "Idli (3, ragi batter), sambar, coconut chutney",
                "portions": "3 idlis, 1 bowl sambar, 2 tbsp chutney",
                "calories": 360, "protein": 12, "carbs": 56, "fat": 8
            },
            "lunch": {
                "title": "Brown Rice + Chicken Curry + Dal",
                "items": "Brown rice (3/4 cup), chicken curry (100g), dal, salad",
                "portions": "3/4 cup rice, 100g chicken, 1 cup dal, salad",
                "calories": 560, "protein": 32, "carbs": 64, "fat": 16
            },
            "snack": {
                "title": "Fruit Smoothie",
                "items": "Banana, curd, oats",
                "portions": "1 banana, 150ml curd, 2 tbsp oats",
                "calories": 200, "protein": 8, "carbs": 34, "fat": 4
            },
            "dinner": {
                "title": "Jowar Roti + Palak Dal + Raita",
                "items": "Jowar roti (1.5), palak dal, raita",
                "portions": "1.5 rotis, 1 bowl palak dal, 1 bowl raita",
                "calories": 480, "protein": 20, "carbs": 52, "fat": 16
            }
        },
        "total_calories": 1600, "total_protein": 72
    },
    "sunday": {
        "meals": {
            "breakfast": {
                "title": "Multigrain Paratha + Curd + Egg",
                "items": "Multigrain paratha (1.5), curd, pickle, 1 boiled egg",
                "portions": "1.5 parathas, 1 bowl curd, pickle, 1 egg",
                "calories": 400, "protein": 16, "carbs": 48, "fat": 14
            },
            "lunch": {
                "title": "Quinoa Biryani + Chicken",
                "items": "Quinoa biryani (3/4 bowl), chicken (100g), raita",
                "portions": "3/4 bowl biryani, 100g chicken, raita",
                "calories": 540, "protein": 30, "carbs": 58, "fat": 16
            },
            "snack": {
                "title": "Sweet Potato + Green Tea",
                "items": "Sweet potato (1 small boiled), green tea",
                "portions": "1 small sweet potato, 1 cup tea",
                "calories": 140, "protein": 2, "carbs": 32, "fat": 1
            },
            "dinner": {
                "title": "Bajra Roti + Dal Tadka + Mixed Veg",
                "items": "Bajra roti (1.5), dal tadka, mixed veg",
                "portions": "1.5 rotis, 1 bowl dal, 1 bowl veg",
                "calories": 470, "protein": 22, "carbs": 52, "fat": 14
            }
        },
        "total_calories": 1550, "total_protein": 70
    }
}


async def seed():
    print("Seeding meal plans...")
    count = 0
    for mode, plan in [("gym", GYM_PLAN), ("no_gym", NO_GYM_PLAN)]:
        for day, data in plan.items():
            doc = {
                "mode": mode,
                "day": day,
                "meals": data["meals"],
                "total_calories": data["total_calories"],
                "total_protein": data["total_protein"],
            }
            result = await meal_plans_collection.update_one(
                {"mode": mode, "day": day},
                {"$set": doc},
                upsert=True,
            )
            count += 1
            action = "inserted" if result.upserted_id else "updated"
            print(f"  {action}: {mode} / {day}")

    print(f"Done. {count} meal plan documents processed.")


if __name__ == "__main__":
    asyncio.run(seed())

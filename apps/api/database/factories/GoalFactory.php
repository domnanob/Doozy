<?php

namespace Database\Factories;

use App\Models\Category;
use App\Models\Goal;
use App\Models\User;
use Illuminate\Database\Eloquent\Factories\Factory;

/**
 * @extends Factory<Goal>
 */
class GoalFactory extends Factory
{
    /**
     * Define the model's default state.
     *
     * @return array<string, mixed>
     */
    public function definition(): array
    {
        return [
            //
            'user_id' => User::factory(), 
            //'category_id' => Category::factory(),
            'title' => fake()->sentence(3)
        ];
    }
}

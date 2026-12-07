<?php

namespace Database\Factories;

use App\Models\Goal;
use App\Models\Task;
use App\Models\User;
use DB;
use Illuminate\Database\Eloquent\Factories\Factory;

/**
 * @extends Factory<Task>
 */
class TaskFactory extends Factory
{
    /**
     * Define the model's default state.
     *
     * @return array<string, mixed>
     */
    public function definition(): array
    {
        return [
            'goal_id' => Goal::factory(),
            'user_id' => fn (array $attributes) => Goal::find($attributes['goal_id'])->user_id,
            'title' => fake()->sentence(3),
            'notes' => fake()->paragraph(),
            'position' => 1
        ];
    }
}

<?php

namespace Database\Factories;

use App\Models\Goal;
use App\Models\Task;
use App\Models\User;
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
            'user_id' => User::factory(),
            'title' => fake()->sentence(3),
            'notes' => fake()->paragraph(),
            'position' => 1
        ];
    }
}

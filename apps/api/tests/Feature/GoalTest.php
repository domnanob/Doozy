<?php

use App\Models\Goal;
use App\Models\Task;
use App\Models\User;

it('creates a goal with tasks', function () {
    $goal = Goal::factory()->has(Task::factory()->count(3))->create();
    expect($goal->tasks)->toHaveCount(3)
        ->and($goal->user)->toBeInstanceOf(User::class);
});
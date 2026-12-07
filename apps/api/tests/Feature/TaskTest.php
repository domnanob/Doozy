<?php

use App\Enums\TaskStatus;
use App\Models\Goal;
use App\Models\Task;

it('ticks a task for the goal owner', function () {
    $goal = Goal::factory()->has(Task::factory())->create();
    $task = $goal->tasks->first();

    $task->update(['status' => TaskStatus::Done, 'completed_at' => now()]);

    expect($task->fresh()->status)->toBe(TaskStatus::Done)
        ->and($task->user_id)->toBe($goal->user_id);
});
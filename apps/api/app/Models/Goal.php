<?php

namespace App\Models;

use App\Enums\GoalStatus;
use App\Enums\GoalType;
use Illuminate\Database\Eloquent\Attributes\Fillable;
use Illuminate\Database\Eloquent\Concerns\HasUuids;
use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Eloquent\Relations\HasMany;
use Illuminate\Database\Eloquent\SoftDeletes;

#[Fillable(['user_id', 'category_id', 'type', 'title', 'icon', 'notes', 'deadline', 'status', 'position', 'completed_at', 'archived_at'])]
class Goal extends Model
{
    /** @use HasFactory<\Database\Factories\GoalFactory> */
    use HasFactory, HasUuids, SoftDeletes;

    protected function casts(): array
    {
        return [
            'type' => GoalType::class, 
            'status' => GoalStatus::class,
            'deadline' => 'date', 
            'completed_at' => 'datetime', 
            'archived_at' => 'datetime'];
    }

    public function user(): BelongsTo { 
        return $this->belongsTo(User::class); 
        }
    public function category(): BelongsTo { 
        return $this->belongsTo(Category::class); 
        }
    public function tasks(): HasMany { 
        return $this->hasMany(Task::class)->orderBy('position'); 
        }
}

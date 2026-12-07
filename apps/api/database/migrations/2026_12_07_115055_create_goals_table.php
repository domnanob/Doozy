<?php

use App\Enums\GoalStatus;
use App\Enums\GoalType;
use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Run the migrations.
     */
    public function up(): void
    {
        Schema::create('goals', function (Blueprint $table) {
        $table->uuid('id')->primary();
        $table->foreignUuid('user_id')->constrained()->cascadeOnDelete();
        $table->foreignUuid('category_id')->nullable()->constrained()->nullOnDelete();
        $table->enum('type', [GoalType::Custom, GoalType::Simple])->default(GoalType::Custom);      // GoalType enum
        $table->string('title', 120);
        $table->string('icon', 16)->nullable();
        $table->text('notes')->nullable();
        $table->date('deadline')->nullable();
        $table->enum('status', [GoalStatus::Active, GoalStatus::Completed, GoalStatus::Archived])->default(GoalStatus::Active);    // GoalStatus enum
        $table->timestamp('completed_at')->nullable();
        $table->timestamp('archived_at')->nullable();
        $table->timestamps();
        $table->softDeletes();
        $table->index(['user_id', 'status']);
        $table->index(['user_id', 'deadline']);
});
    }

    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
        Schema::dropIfExists('goals');
    }
};

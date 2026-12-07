<?php

use App\Enums\Locale;
use App\Enums\Theme;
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
        Schema::create('users', function (Blueprint $table) {
            $table->uuid('id')->primary();
            $table->string('display_name', 80);
            $table->string('email')->unique();
            $table->string('password');
            $table->text('avatar_url')->nullable();
            $table->enum('locale', [Locale::English, Locale::Hungarian])->default(Locale::English);
            $table->enum('theme', [Theme::Light, Theme::Dark, Theme::System])->default(Theme::Dark);
            $table->string('timezone', 64)->default('Europe/Budapest');
            $table->timestampTz('email_verified_at')->nullable();
            $table->timestampTz('onboarding_completed_at')->nullable();
            $table->timestampTz('terms_accepted_at')->nullable();
            $table->rememberToken();
            $table->timestampTz('created_at')->nullable();
            $table->timestampTz('updated_at')->nullable();
            $table->softDeletes();
        });

        Schema::create('password_reset_tokens', function (Blueprint $table) {
            $table->string('email')->primary();
            $table->string('token');
            $table->timestampTz('created_at')->nullable();
        });

        Schema::create('sessions', function (Blueprint $table) {
            $table->string('id')->primary();
            $table->foreignUuId('user_id')->nullable()->index();
            $table->string('ip_address', 45)->nullable();
            $table->text('user_agent')->nullable();
            $table->longText('payload');
            $table->integer('last_activity')->index();
        });
    }

    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
        Schema::dropIfExists('users');
        Schema::dropIfExists('password_reset_tokens');
        Schema::dropIfExists('sessions');
    }
};

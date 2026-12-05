# Graph Report - FactorioAI  (2026-12-05)

## Corpus Check
- 240 files · ~540,244 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 2, .example 1, .tsv 1)

## Summary
- 7080 nodes · 17009 edges · 263 communities (220 shown, 43 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 1828 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `85a1df82`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- crew.py
- _crew
- control.lua
- .link
- assess.py
- zones.py
- create_app
- Zones
- Backend
- overseer.py
- modules.py
- Site
- nodes.py
- FactorioBackend
- .cells
- _crew
- SimBackend
- FreeWorld
- play
- ._connect
- automation_bot.py
- fresh_zones
- test_goal_caps_and_saves.py
- Foreman
- SteamPower
- What changed
- arena/cli.py
- test_zones.py
- ._plan_link
- .research
- _segment1_built
- test_brain_unstuck.py
- SmelterColumn
- monitor.py
- Tile
- llm_common.py
- controller.py
- log
- design_memory.py
- design_factory
- agenda.py
- lay_bus
- Workshop
- freeplay-open.yaml
- agenda_of
- math
- evals/cli.py
- test_head_columns.py
- RunSession
- designer.py
- Net
- test_electric_smelting.py
- test_overseer.py
- freeplay-green.yaml
- GridWorld
- test_workshop.py
- ElectricMine
- spend.py
- test_automation.py
- get
- test_lifecycle.py
- world.py
- test_openai_bot.py
- purity.py
- triage.py
- check.py
- mall.py
- outposts.py
- Nets
- score.py
- test_zones_oil_zone.py
- Crew
- Knowledge
- Outpost
- slot_grow.py
- Run
- test_oil_supply.py
- gaps.py
- SegBlock
- test_fab_slots.py
- supply.py
- start_inventory
- _link_crew
- test_gaps.py
- Settings
- build_order.py
- crew_bot.py
- _D
- Base
- workshop.py
- test_belt_safety.py
- belts.py
- test_progress_first.py
- world.py
- factorio
- factorio
- test_oil_scout.py
- ._minute
- test_era_research.py
- persist.py
- level3-delivery-timed.yaml
- YardWorld
- config.py
- The brain bot
- gateway.py
- level3-delivery.yaml
- test_kit_gather.py
- blue_metrics.py
- test_build_order.py
- next_step
- cells.py
- level1-iron.yaml
- test_chiplets.py
- test_freeplay.py
- test_power_wiring.py
- _design_segment
- telemetry.py
- 6. Plan
- ArenaClient
- test_modular_factory.py
- test_run_fixes.py
- slot_build
- Module
- roadmap
- level2-bootstrap-timed.yaml
- stream/watchdog.py
- test_seed_vetting.py
- SlotBlocked
- slots.py
- level2-bootstrap.yaml
- openai_bot.py
- .free
- build
- Why the bot stalls at blue science (analysis, 2026-11-30)
- test_belt_mains.py
- test_controller.py
- Factory
- ._design_at
- llm_place.py
- start_inventory
- _run
- test_gateway.py
- test_cell_purity.py
- test_courier_mid_build.py
- .prefetch
- Ledger
- obs_setup.py
- test_workshop_mine_and_silo
- test_design_memory.py
- test_mall.py
- test_trapped.py
- start_inventory
- sandbox-workshop.yaml
- suites
- points
- test_sim.py
- load_env
- add_pumps
- rates
- rate
- test_fab_plan.py
- types
- test_upgrade28.py
- controller.py
- Obstacles
- Plan: past blue science, measurably (2026-12-01)
- test_bus_audit.py
- test_bus_iron_join.py
- test_remove_stash.py
- pytest
- situation
- automation-realtime.yaml
- test_chop_stale_trees.py
- ._finish_outpost_once
- .can_make
- automation.yaml
- Why we didn't advance: the root causes
- config.yaml
- test_self_upgrade_5.py
- test_patch_use.py
- test_refinery_ports.py
- test_supply.py
- test_zones_wells.py
- Logistics that scale: lines, a bus, and inputs as nodes
- Watchdog
- test_belt_integrity.py
- test_bottleneck.py
- test_claude_adapter.py
- test_floors.py
- points
- points
- score
- score
- green-d1de4b
- test_frontier_aging.py
- test_zones_twins.py
- ._remember
- ._trace
- green-148b5e
- green-3682a2
- plastics-148b5e
- plastics-3682a2
- plastics-d1de4b
- red-3682a2
- red-d1de4b
- test_factorio.py
- Overseer
- budgets
- budgets
- W
- FakeWorld
- LLMAssessor
- route_poles
- test_workshop_room.py
- FactorioAI freeplay: how to work on this repo
- budgets
- limits
- milestones
- max_teardowns
- Evals: measured progress for the brain bot
- power_room
- Eval scoreboard
- OilWorld
- ScriptedStrategist
- full
- profiles
- red-to-green
- test_a_pumpjack_build_with_too_few_wells_looks_for_another_field_first
- green-to-plastic
- test_a_workshop_whose_water_is_out_of_reach_fails_before_power_is_built
- Preempted
- factorio-arena
- typing
- FeedCrew
- modfit.py
- StorageWorld
- TileWorld
- .build
- _layout
- FuelCrew
- test_power_feed.py
- RuleFixer
- ResponsesAdapter
- test_feeds.py
- test_mine_upgrades.py
- OilRun
- test_overseer_override.py
- growth_steps
- test_a_link_pole_another_site_is_wired_over_stays_standing_and_becomes_its_pole
- _signature
- _pole_groups
- test_rule_fixer_digs_out_a_wedged_character_then_sets_the_goal_aside

## God Nodes (most connected - your core abstractions)
1. `Crew` - 478 edges
2. `Site` - 393 edges
3. `FreeWorld` - 150 edges
4. `Base` - 130 edges
5. `_crew()` - 111 edges
6. `Zones` - 81 edges
7. `Grid` - 69 edges
8. `Workshop` - 69 edges
9. `play()` - 69 edges
10. `GridWorld` - 59 edges

## Surprising Connections (you probably didn't know these)
- `Phase 2: one feed per input (aggregate the demand side, `fab/`)` --references--> `plan()`  [INFERRED]
  docs/logistics-plan.md → bots/fab/recipes.py
- `Rounds tonight (rules profile, ladder, 10 games at once from round 2)` --references--> `_design_segment()`  [INFERRED]
  evals/LOG.md → bots/brain/zones.py
- `Step 8: map vetting` --references--> `pick_seed()`  [INFERRED]
  docs/run-4f7178-review.md → stream/watchdog.py
- `Small: hours each, low risk` --references--> `head_supply()`  [INFERRED]
  docs/blue-science-stall-analysis.md → bots/brain/zones.py
- `À corriger en priorité` --references--> `BuildError`  [INFERRED]
  passation.md → bots/automation_bot.py

## Import Cycles
- 2-file cycle: `bots/brain/build_order.py -> bots/brain/zones.py -> bots/brain/build_order.py`
- 2-file cycle: `bots/brain/modules.py -> bots/brain/oil_zone.py -> bots/brain/modules.py`
- 2-file cycle: `bots/brain/modules.py -> bots/brain/outposts.py -> bots/brain/modules.py`
- 2-file cycle: `bots/brain/modules.py -> bots/brain/workshop.py -> bots/brain/modules.py`
- 2-file cycle: `bots/brain/oil_zone.py -> bots/brain/zones.py -> bots/brain/oil_zone.py`
- 3-file cycle: `bots/brain/modules.py -> bots/brain/zones.py -> bots/brain/oil_zone.py -> bots/brain/modules.py`

## Communities (263 total, 43 thin omitted)

### Community 1 - "crew.py"
Cohesion: 0.04
Nodes (47): _centre(), coal_belts_ready(), lines_ready(), makes_text(), idle_sites(), is_idle(), _makers(), mall_goal() (+39 more)

### Community 2 - "_crew"
Cohesion: 0.07
Nodes (38): _crew(), free_everywhere(), _linked_iron_mine(), _mine(), _smelting_crew(), StubKn, test_a_failed_storage_chest_never_fails_the_goal(), test_a_goal_pauses_only_at_a_safe_point() (+30 more)

### Community 3 - "control.lua"
Cohesion: 0.09
Nodes (75): A.advance(), A.batch(), A.craft(), A.extract(), A.insert(), A.mine(), A.move(), A.observe() (+67 more)

### Community 4 - ".link"
Cohesion: 0.03
Nodes (5): row(), supplied(), Built 2026-11-24: belts stay, sources change (less upkeep), Built 2026-11-24 (fifth patch, mid-run in 20261124-120854): far sources get their trunk by themselves, The weak link: everything is point-to-point

### Community 5 - "assess.py"
Cohesion: 0.03
Nodes (49): health(), coal_belts_ready(), coal_chain_alerts(), coal_fix(), depleted_alerts(), detect(), electric_coal(), far_link_fix() (+41 more)

### Community 6 - "zones.py"
Cohesion: 0.04
Nodes (49): add_extra(), after_build(), assign_slots(), attach(), bus_state(), cheap_belts(), _check_oil_slots(), column_feed() (+41 more)

### Community 7 - "create_app"
Cohesion: 0.09
Nodes (16): RunManager, loop(), create_app(), http(), make_settings(), manager(), settings(), token() (+8 more)

### Community 8 - "Zones"
Cohesion: 0.04
Nodes (7): final_labs(), report_of(), _same_block(), SegBlock, slot_build(), _spare(), Zones

### Community 9 - "Backend"
Cohesion: 0.07
Nodes (16): Backend, _item_stats(), _milestones(), _normalise_catalog(), fix(), _score_breakdown(), _ScorerView, Score (+8 more)

### Community 10 - "overseer.py"
Cohesion: 0.05
Nodes (31): _belt_mains(), _belt_mains(), _brief_goal(), _brief_site(), _compact_roadmap(), _failure_counts(), mall_view(), _nodes() (+23 more)

### Community 11 - "modules.py"
Cohesion: 0.06
Nodes (29): _box_around(), _focus(), _place_inputs(), _pockets(), port_access_problems(), port_escapes(), _route_layouts(), wire() (+21 more)

### Community 12 - "Site"
Cohesion: 0.03
Nodes (13): heal_powered(), _site_key(), Site, Built 2026-11-24 (fourth patch, mid-run in 20261124-120854): blue science not thrown away, test_an_outpost_fed_columns_line_carries_no_more_than_its_drills_mine(), test_electric_sites_get_no_coal_belt_retrofit_and_no_fuel_alert(), test_a_link_into_a_feed_registers_without_a_chest(), test_spare_science_is_no_failed_link() (+5 more)

### Community 13 - "nodes.py"
Cohesion: 0.04
Nodes (45): burner_swap_alerts(), flows(), _nodes_view(), consumer_block(), drop_done_copies(), close(), fail_signature(), _full() (+37 more)

### Community 14 - "FactorioBackend"
Cohesion: 0.07
Nodes (7): BackendError, FactorioBackend, _refresh_script(), _RemoteCaller, RconClient, RconError, cmd_catalog()

### Community 16 - "_crew"
Cohesion: 0.08
Nodes (55): failed_before_logistics(), test_a_steel_column_takes_iron_plates_by_link_and_puts_steel_in_chests(), _amounts(), _consumer(), _link(), _mine(), test_a_belt_from_a_source_that_is_gone_is_relinked_from_a_living_one(), test_a_dense_field_puts_drills_on_both_sides_of_one_belt_with_poles_in_the_gaps() (+47 more)

### Community 17 - "SimBackend"
Cohesion: 0.08
Nodes (19): _box(), _clean(), _dist_to_box(), Ent, SimBackend, _tiles(), Outcome, craft_ticks() (+11 more)

### Community 18 - "FreeWorld"
Cohesion: 0.05
Nodes (6): FreeWorld, fresh(), scan_oil(), test_belts_in_a_job_are_tagged_and_isolated_with_their_joins_allowed(), test_fresh_stats_reads_again_only_when_the_last_read_is_a_game_minute_old(), test_the_oil_search_remembers_how_far_it_went_and_goes_farther_each_try()

### Community 19 - "play"
Cohesion: 0.08
Nodes (18): autosave_due(), play(), ask(), consult(), day_check(), inside_save(), log(), recover() (+10 more)

### Community 21 - "automation_bot.py"
Cohesion: 0.08
Nodes (24): block_tiles(), build_belt(), build_block(), build_copper(), build_poles(), build_power(), BuildError, centre() (+16 more)

### Community 22 - "fresh_zones"
Cohesion: 0.08
Nodes (46): _fed_by(), _head(), test_a_fed_head_port_whose_belt_brings_too_little_gets_its_own_field_and_a_second_trunk(), test_a_head_port_that_gets_what_the_era_takes_asks_for_nothing(), test_a_port_fed_through_one_inserter_gets_at_most_an_inserters_worth(), test_a_short_steel_head_port_gets_a_column_sized_to_the_gap_every_time_it_runs_short(), test_spare_sources_that_cover_the_gap_get_a_trunk_but_no_new_field(), test_the_head_fields_column_goes_beside_the_bus_head() (+38 more)

### Community 23 - "test_goal_caps_and_saves.py"
Cohesion: 0.16
Nodes (17): _capped_crew(), _kn(), _safe_crew(), test_a_factory_that_failed_to_fit_three_times_is_built_per_stage(), build(), test_a_feeder_whose_recipe_is_locked_fails_the_build_at_once_instead_of_researching(), test_a_locked_chain_is_named_and_craft_triggers_do_not_count(), test_a_safe_point_saves_only_when_nothing_is_half_done() (+9 more)

### Community 25 - "Foreman"
Cohesion: 0.06
Nodes (11): Foreman, _blue_workshop(), _crew(), _look(), StubKn, StubWorld, test_a_producing_courier_fed_site_is_not_broken_removed_or_replaced_without_an_override(), test_measured_rate_comes_from_the_looks_and_the_log_is_bounded_and_pickles() (+3 more)

### Community 26 - "SteamPower"
Cohesion: 0.05
Nodes (11): PumpRejected, SteamPower, tap(), accept(), test_the_old_one_pole_station_fails_the_check(), _supplied(), test_every_engine_of_a_two_engine_station_has_a_pole_in_reach(), test_a_failed_tap_takes_its_pieces_back_and_builds_with_a_pump_of_its_own() (+3 more)

### Community 27 - "What changed"
Cohesion: 0.09
Nodes (17): goal(), oil_check(), route_ok(), uses_bus(), _along_of(), bus_reach(), bus_reach_items(), feeder_check() (+9 more)

### Community 28 - "arena/cli.py"
Cohesion: 0.06
Nodes (32): _bench_args(), _claude_defaults(), cmd_add_team(), cmd_chiplet_bench(), cmd_eval_seeds(), cmd_local_run(), cmd_monitor(), cmd_replay() (+24 more)

### Community 29 - "test_zones.py"
Cohesion: 0.07
Nodes (32): test_on_a_map_with_crude_the_line_joins_the_stub_and_the_oil_block_designs_clean(), brain_world(), DummyRun, test_a_block_flat_out_for_ten_minutes_gets_its_copy_and_later_goals_build_it(), test_a_make_block_left_unbuilt_is_named_after_a_while_and_not_again_at_once(), test_a_segment_opened_without_copies_is_never_replanned_with_them(), test_a_slot_block_whose_site_is_taken_up_is_offered_again(), test_copies_go_in_the_spare_slots_and_leave_the_era_blocks_where_they_were() (+24 more)

### Community 30 - "._plan_link"
Cohesion: 0.05
Nodes (10): ore_ground(), route_belt(), route_len(), far_at(), probe(), reach(), reach_at(), roomy() (+2 more)

### Community 32 - "_segment1_built"
Cohesion: 0.07
Nodes (33): slow(), _crew_for(), _segment1_built(), test_a_factory_no_era_plans_joins_the_zones_bus_fed(), test_a_factory_no_era_plans_takes_a_general_slot_and_later_eras_plan_around_it(), test_an_old_world_with_a_segment_one_floorplan_stays_in_segment_one(), test_segment_two_takes_over_keeping_what_stays_and_reworking_what_changed(), test_segment_two_waits_for_blue_recipes_but_not_for_its_head_inputs() (+25 more)

### Community 33 - "test_brain_unstuck.py"
Cohesion: 0.14
Nodes (13): FakeRun, _pocket_world(), PocketMoves, SizeKn, test_a_pocket_longer_than_the_short_probe_is_still_boxed_in(), test_an_alert_without_a_fix_does_not_break_the_report(), test_mine_says_why_when_no_tile_is_reachable(), test_mine_skips_ore_under_our_buildings() (+5 more)

### Community 34 - "SmelterColumn"
Cohesion: 0.09
Nodes (6): line_record(), reserved(), SmelterColumn, test_an_electric_column_takes_its_trunk_and_puts_plates_on_one_line_without_coal(), test_spots_near_put_the_columns_foot_a_few_belts_from_the_port(), test_a_furnace_column_is_a_line_but_steel_stays_in_chests()

### Community 35 - "monitor.py"
Cohesion: 0.07
Nodes (27): _handler(), do_GET(), do_POST(), _send(), _head_scan(), _json(), last_action(), personal_best() (+19 more)

### Community 36 - "Tile"
Cohesion: 0.05
Nodes (18): _anchors(), _base_ledger(), _claim(), _dilate(), known_wells(), plan_floor(), planning_scan(), rect_tiles() (+10 more)

### Community 37 - "llm_common.py"
Cohesion: 0.16
Nodes (12): anthropic_tools(), main(), play(), budget_rules(), budgets_spent(), _enum(), finish(), run_tool() (+4 more)

### Community 38 - "controller.py"
Cohesion: 0.08
Nodes (21): Advance, Batch, Craft, Extract, Insert, _known(), Mine, Move (+13 more)

### Community 39 - "log"
Cohesion: 0.10
Nodes (17): request_control(), request_resume(), _running(), saves(), git_push(), log(), obs_call(), obs_scene() (+9 more)

### Community 40 - "design_memory.py"
Cohesion: 0.08
Nodes (16): anchor_of(), candidates(), kit_of(), load(), middle(), place(), rate_ok(), _rel() (+8 more)

### Community 41 - "design_factory"
Cohesion: 0.08
Nodes (18): load_cases(), main(), make_designer(), run_bench(), check(), design_factory(), LLMDesigner, synth() (+10 more)

### Community 42 - "agenda.py"
Cohesion: 0.08
Nodes (14): Agenda, tag(), _anchor(), _near(), now_of(), reason_key(), _say(), _short() (+6 more)

### Community 43 - "lay_bus"
Cohesion: 0.05
Nodes (33): record(), stands(), Zones (hybrid), adopt_bus(), _already_there(), bus_audit(), bus_check(), bus_first() (+25 more)

### Community 44 - "Workshop"
Cohesion: 0.06
Nodes (7): District, footprint(), Workshop, plan_for(), free_tile(), pump_free(), test_a_far_fluid_line_records_how_many_pumps_it_needs()

### Community 45 - "freeplay-open.yaml"
Cohesion: 0.04
Nodes (47): assembler_recipes, backends, budgets, actions, idle_tail_ticks, idle_timeout_seconds, min_action_gap_ticks, observes (+39 more)

### Community 46 - "agenda_of"
Cohesion: 0.04
Nodes (54): agenda_of(), _own_refusals(), _short(), apply(), apply_orders(), _bare(), _bus_ids(), carry_over() (+46 more)

### Community 47 - "math"
Cohesion: 0.07
Nodes (21): _build(), coal_need(), corridor_ids(), crude_need(), design_oil(), _floor(), freeable(), has_room() (+13 more)

### Community 48 - "evals/cli.py"
Cohesion: 0.10
Nodes (39): cfg(), checkpoints(), cmd_backfill(), cmd_board(), cmd_checkpoint_add(), cmd_compare(), cmd_run(), cmd_scan() (+31 more)

### Community 49 - "test_head_columns.py"
Cohesion: 0.10
Nodes (26): _head_column(), _join_crew(), _probe_crew(), SeenWorld, test_a_head_routed_field_gets_a_column_whose_foot_is_by_the_head(), test_a_head_routed_field_with_no_room_by_the_head_is_placed_as_before(), test_a_second_field_joins_the_head_columns_trunk_when_its_lane_and_column_take_it(), test_finishing_a_joined_field_lays_its_trunk_into_the_first_trunks_side() (+18 more)

### Community 50 - "RunSession"
Cohesion: 0.10
Nodes (8): ArenaError, _iso(), _now(), RunSession, game_catalog(), result(), team_of(), test_a_saved_session_carries_on_with_its_clock_and_counters()

### Community 51 - "designer.py"
Cohesion: 0.07
Nodes (20): spent_budgets(), check_station(), ChipletDesigner, _cr(), DesignError, footprint(), parse_parts(), _placed() (+12 more)

### Community 52 - "Net"
Cohesion: 0.13
Nodes (17): from_record(), t(), dir_between(), PinSite, Net, _adjacent(), _axis_dir(), _between() (+9 more)

### Community 53 - "test_electric_smelting.py"
Cohesion: 0.13
Nodes (21): _circuits_to_spare(), electric_swap_alerts(), power_headroom_alerts(), power_short_kw(), _coal_column(), _coal_row(), _oil_crew(), _research_crew() (+13 more)

### Community 54 - "test_overseer.py"
Cohesion: 0.07
Nodes (19): RuleAssessor, Supervisor, _base_with_idle_drills(), test_a_build_with_work_in_it_is_paused_not_dropped(), test_a_forbidden_goal_is_refused_even_when_another_build_would_start_it(), test_a_goal_that_does_nothing_for_long_is_dropped_by_the_stall_guard(), test_an_urgent_fix_gets_past_its_orders_and_rule_fixes_go_first(), test_it_does_not_order_what_runs_or_waits_and_at_most_order_max() (+11 more)

### Community 55 - "freeplay-green.yaml"
Cohesion: 0.04
Nodes (44): assembler_recipes, backends, budgets, actions, idle_tail_ticks, idle_timeout_seconds, min_action_gap_ticks, observes (+36 more)

### Community 56 - "GridWorld"
Cohesion: 0.05
Nodes (49): orphan_alerts(), supplying(), test_a_belt_with_nothing_to_spare_and_no_spare_source_near_lends_nothing(), _two_coal_belts(), test_relink_lays_one_sites_inputs_again_and_leaves_the_site_standing(), _coal_crew(), GridWorld, _link_crew() (+41 more)

### Community 57 - "test_workshop.py"
Cohesion: 0.08
Nodes (17): FakeWorld, _kn(), PumpBase, test_a_courier_fed_workshop_never_stands_in_for_a_belt_factory(), test_a_full_floor_starts_a_second_floor_with_its_own_fluids(), test_big_chains_are_split_into_factories_that_feed_each_other(), test_blue_science_floor_routes_every_fluid(), test_book_builds_a_research_station_then_belts_science_to_it() (+9 more)

### Community 58 - "ElectricMine"
Cohesion: 0.09
Nodes (10): drill_ore(), ElectricMine, thin_ground(), _hand_row(), test_a_hand_fed_rows_coal_strip_is_kept_free_and_its_belt_still_fits_there(), test_a_coal_row_of_drills_into_chests_keeps_a_tile_for_its_pole(), test_a_fuel_unit_lifts_coal_from_its_belt_into_its_furnace_and_fits_beside_the_next(), test_a_row_built_before_logistics_gets_its_coal_belt_where_it_stands() (+2 more)

### Community 59 - "spend.py"
Cohesion: 0.26
Nodes (7): DailySpend, default_cap(), ledger_path(), _read(), spent_today(), test_no_cap_never_slows_anything(), test_sessions_add_up_and_the_modes_follow_the_day_total()

### Community 60 - "test_automation.py"
Cohesion: 0.09
Nodes (17): score_run(), FakeFactory, red_factory(), req(), _session(), test_config_validation(), test_connect_power_uses_a_station_a_factory_built(), test_only_fuel_may_be_inserted_by_hand() (+9 more)

### Community 61 - "get"
Cohesion: 0.07
Nodes (17): Catalog, get(), load(), StubWorld, test_idle_labs_get_research_even_while_a_build_runs(), test_idle_labs_get_the_next_milestone_tech(), test_power_demand_is_what_the_network_draws_not_every_machine_at_full_work(), kn() (+9 more)

### Community 62 - "test_lifecycle.py"
Cohesion: 0.07
Nodes (33): relocate_fix(), _copper_row(), _link(), _research(), _row(), test_a_busy_workshop_item_gets_a_belt_factory_and_its_cell_retires(), test_a_line_lends_to_taps_only_past_its_last_furnace(), test_a_link_laid_on_the_first_tile_of_a_line_is_taken_up_once_to_be_laid_again() (+25 more)

### Community 63 - "world.py"
Cohesion: 0.16
Nodes (9): _setup(), test_a_failing_step_says_why_and_what_was_done_before_it(), test_a_hand_placed_underground_belt_carries_its_belt_type_to_the_game(), test_any_list_of_direct_actions_is_done_as_said_even_walking_in_circles(), test_hand_steps_never_lay_or_cut_a_fluid_line(), _setup(), test_no_alert_before_modules_can_be_had_and_a_half_filled_site_is_finished_later(), test_nothing_without_the_research() (+1 more)

### Community 64 - "test_openai_bot.py"
Cohesion: 0.11
Nodes (21): FakeModel, level1(), reply(), same_map_runs(), ScriptReplay, test_batch_stops_after_first_failure(), test_bot_plays_a_time_only_level(), test_compact_memory_keeps_prompts_flat_and_scores_the_same() (+13 more)

### Community 65 - "purity.py"
Cohesion: 0.11
Nodes (20): tier_of(), _ahead(), _beyond(), cell_check(), check(), _chunks(), _foreign(), _held() (+12 more)

### Community 66 - "triage.py"
Cohesion: 0.09
Nodes (18): _blocked(), _covering(), _crafter(), diagnose(), diagnoses(), _links_into(), makes_per_min(), nominal_rates() (+10 more)

### Community 67 - "check.py"
Cohesion: 0.27
Nodes (4): _components(), _dist(), plan_poles(), score()

### Community 68 - "mall.py"
Cohesion: 0.10
Nodes (21): check(), chest_key(), chests_of(), hand_crafted(), has_mall(), _makeable(), mall_sites(), note_stock() (+13 more)

### Community 69 - "outposts.py"
Cohesion: 0.07
Nodes (22): burner_furnace(), furnace_choice(), _box_near(), can_grow(), field_room(), _near_line(), near_patches(), outlook() (+14 more)

### Community 70 - "Nets"
Cohesion: 0.11
Nodes (18): _add(), _dir(), _end_ok(), line_from_entities(), joins(), partner(), reach(), Nets (+10 more)

### Community 71 - "score.py"
Cohesion: 0.10
Nodes (17): base_of(), check(), dead_minutes(), events(), first_sustained(), rate(), samples(), score() (+9 more)

### Community 72 - "test_zones_oil_zone.py"
Cohesion: 0.16
Nodes (16): well_amount(), _crew(), _field_wells(), _fresh(), OilFakeWorld, _planned(), test_a_pumpjack_a_workshop_draws_on_keeps_its_well(), test_oil_slots_are_sized_for_the_final_era_and_the_zone_designs_clean() (+8 more)

### Community 74 - "Knowledge"
Cohesion: 0.09
Nodes (4): CraftPlan, Knowledge, need(), visit()

### Community 75 - "Outpost"
Cohesion: 0.11
Nodes (7): foreign_ore(), mixes_ore(), belt_drills(), Outpost, test_no_drill_goes_where_it_would_also_mine_a_neighbouring_ore(), test_a_one_sided_field_fills_the_other_side_of_its_belt_before_it_grows_upstream(), test_an_outpost_never_puts_more_on_one_trunk_than_its_belt_carries()

### Community 76 - "slot_grow.py"
Cohesion: 0.09
Nodes (13): design_of(), extend(), extends(), _grown(), GrowPlan, _per_machine(), _poles(), _room() (+5 more)

### Community 77 - "Run"
Cohesion: 0.09
Nodes (4): CrewWorld, _belt_opts(), Run, test_an_underground_the_game_turned_round_fails_the_link_so_it_is_routed_around()

### Community 78 - "test_oil_supply.py"
Cohesion: 0.14
Nodes (14): Base, _crew(), _jack(), _kn(), _site(), test_a_crude_starved_floor_gets_pumpjacks_on_free_wells(), test_a_floor_the_crude_cannot_reach_is_swapped_before_any_cell_is_placed(), test_a_pumpjack_whose_output_lies_on_reserved_land_is_turned() (+6 more)

### Community 79 - "gaps.py"
Cohesion: 0.12
Nodes (20): alerts(), audit(), _drop_standing(), _feed_ends(), holes(), ahead(), bridge(), downstream() (+12 more)

### Community 80 - "SegBlock"
Cohesion: 0.10
Nodes (10): best(), candidates(), block_target(), _flat_out(), grow_check(), grow_slot(), _growth_way(), in_place_plan() (+2 more)

### Community 81 - "test_fab_slots.py"
Cohesion: 0.10
Nodes (15): test_crew_director_reply_is_filtered_to_known_skills(), drc(), Fake, open_grid(), slot_ids(), test_a_repair_round_moves_one_machine_and_then_routes(), first(), route_all() (+7 more)

### Community 82 - "supply.py"
Cohesion: 0.12
Nodes (13): expand_fix(), _column_furnace(), _electric(), least_units(), mining_options(), near_field(), _ore_per(), _patch_full() (+5 more)

### Community 83 - "start_inventory"
Cohesion: 0.06
Nodes (32): start_inventory, assembling-machine-1, assembling-machine-2, automation-science-pack, boiler, burner-inserter, chemical-plant, coal (+24 more)

### Community 84 - "_link_crew"
Cohesion: 0.11
Nodes (19): OpenWorld, test_a_fed_factory_is_placed_beside_the_line_it_draws_on_first(), test_a_line_carries_what_its_furnaces_make_and_an_upgrade_raises_it(), test_supply_spots_put_lines_with_spare_first_and_skip_a_drawn_line(), test_the_ledger_shows_each_line_with_what_is_drawn_and_who_draws(), _base(), _line_row(), MineWorld (+11 more)

### Community 85 - "test_gaps.py"
Cohesion: 0.13
Nodes (15): _site28(), SizeKn, StubCrew, test_a_dead_end_is_never_bridged_into_an_unfed_port_line(), test_a_gap_that_stays_blocked_gives_up_and_asks_for_a_rebuild(), test_a_line_is_never_closed_into_a_loop(), test_a_whole_site_has_no_holes(), test_a_world_pickled_with_a_plain_obstacle_dict_carries_over() (+7 more)

### Community 86 - "Settings"
Cohesion: 0.16
Nodes (7): hash_token(), Settings, TeamAuth, build_report(), leaderboard(), _load_runs(), _spark()

### Community 87 - "build_order.py"
Cohesion: 0.12
Nodes (17): allows(), _built_keys(), for_report(), front(), has_order(), _keyed(), _kit(), _makes() (+9 more)

### Community 88 - "crew_bot.py"
Cohesion: 0.10
Nodes (9): classify(), Crew, Foreman, fresh_report(), LLMDirector, main(), play(), report() (+1 more)

### Community 89 - "_D"
Cohesion: 0.14
Nodes (6): _D, _ladder(), _LadderWorld, test_a_place_that_walls_an_input_off_is_skipped_for_the_next(), test_supply_places_score_every_plate_and_the_consumer_together(), test_with_no_place_passing_the_best_is_built_with_a_warning_but_never_where_it_failed()

### Community 90 - "Base"
Cohesion: 0.09
Nodes (23): Base, _crew(), test_a_depot_stands_by_a_powered_pole_with_its_belt_way_in_kept_free(), test_a_fed_depot_counts_as_a_plate_source(), test_the_crew_builds_one_depot_when_plates_leave_on_belts(), crew_for(), DummyRun, lay() (+15 more)

### Community 91 - "workshop.py"
Cohesion: 0.09
Nodes (11): _amount(), Need, Plan, Planner, need(), cell_layout(), _copy_nets(), inserter_kind() (+3 more)

### Community 92 - "test_belt_safety.py"
Cohesion: 0.10
Nodes (16): BeltWorld, _coal_link(), _iron_link(), _rate_crew(), _spilled_world(), _tapped_world(), test_a_belt_carrying_something_else_is_an_urgent_alert_for_the_rule_floor(), test_a_belt_tap_is_never_another_items_line_nor_a_belt_tagged_with_something_else() (+8 more)

### Community 93 - "belts.py"
Cohesion: 0.12
Nodes (12): _add(), count(), job_for(), lay_belt(), link_joins(), _route(), strip_blocked(), strip_ends() (+4 more)

### Community 94 - "test_progress_first.py"
Cohesion: 0.46
Nodes (5): _crew(), _mine(), test_a_mine_running_out_is_not_rebuilt_while_the_other_mines_give_plenty(), test_a_mine_the_base_would_run_short_without_is_rebuilt(), test_plates_count_against_plates_and_no_statistics_means_needed()

### Community 95 - "world.py"
Cohesion: 0.17
Nodes (8): crude_burn(), more_pumpjacks(), crude_per_min(), free_wells(), pumped_wells(), pumpjacks_for(), well_tile(), What was changed (2026-11-30, the fix plan)

### Community 96 - "factorio"
Cohesion: 0.07
Nodes (28): backend, eval, open, reveal_scores, factorio, advance_speed, boot_timeout_seconds, container_prefix (+20 more)

### Community 97 - "factorio"
Cohesion: 0.07
Nodes (28): backend, eval, open, reveal_scores, factorio, advance_speed, boot_timeout_seconds, container_prefix (+20 more)

### Community 98 - "test_oil_scout.py"
Cohesion: 0.10
Nodes (17): _Base, _crew(), _design_world(), new_floor(), _patrol_crew(), __init__(), test_a_workshop_whose_water_is_out_of_reach_asks_for_pumps_instead_of_standing_dry(), test_an_oil_workshop_goes_beside_the_pumpjacks_while_pumps_cannot_be_had() (+9 more)

### Community 100 - "test_era_research.py"
Cohesion: 0.12
Nodes (15): drop_off_era(), era_packs(), era_techs(), focus_era(), furnaces_short(), hold(), why(), _crew() (+7 more)

### Community 101 - "persist.py"
Cohesion: 0.12
Nodes (14): capture(), index(), _modules_state(), _picklable(), put_back(), _quietly(), read(), restore() (+6 more)

### Community 102 - "level3-delivery-timed.yaml"
Cohesion: 0.07
Nodes (27): backends, budgets, action_ticks, actions, idle_tail_ticks, idle_timeout_seconds, observes, ticks (+19 more)

### Community 103 - "YardWorld"
Cohesion: 0.11
Nodes (8): _crew(), Kn, test_a_build_that_needs_a_storage_chests_tile_moves_the_chest_with_its_contents(), test_a_kit_comes_back_out_of_storage_instead_of_being_crafted_again(), test_a_removal_that_fills_the_inventory_leaves_things_in_storage_and_goes_on(), test_storage_chests_go_into_a_yard_in_a_clearing_not_beside_the_character(), test_the_storage_site_is_never_removed(), YardWorld

### Community 104 - "config.py"
Cohesion: 0.12
Nodes (14): Budgets, _Cfg, Competition, EvalCfg, FactorioCfg, GatewayCfg, _known_item(), Limits (+6 more)

### Community 105 - "The brain bot"
Cohesion: 0.07
Nodes (27): A base that runs on its own, then the next tier, Growing out of hands, How far it gets today, How the LLM is used, Keeping the books straight as the base changes, Outposts: ore from farther away, Running on its own, The brain bot (+19 more)

### Community 106 - "gateway.py"
Cohesion: 0.10
Nodes (9): BodyLimit, limited_receive(), _BodyTooLarge, build_app(), _arena_error(), _crash(), _http(), _err() (+1 more)

### Community 107 - "level3-delivery.yaml"
Cohesion: 0.07
Nodes (26): backends, budgets, actions, idle_tail_ticks, idle_timeout_seconds, observes, ticks, wall_clock_seconds (+18 more)

### Community 108 - "test_kit_gather.py"
Cohesion: 0.15
Nodes (15): _crew(), _gathered(), _kn(), test_a_big_factory_kit_gathers_exactly_its_raw_plan(), test_a_kit_that_cannot_fit_even_crafted_fails_at_once_with_the_reason(), test_a_kit_whose_raw_does_not_fit_the_inventory_is_made_in_parts(), test_an_extra_make_asks_once_for_its_own_raw_items(), test_no_single_gather_goes_past_one_and_a_half_times_the_kits_raw_plan() (+7 more)

### Community 109 - "blue_metrics.py"
Cohesion: 0.29
Nodes (7): _at(), dead_minutes(), events(), first_rise(), main(), measure(), samples()

### Community 110 - "test_build_order.py"
Cohesion: 0.12
Nodes (17): _crew(), _kit(), _KN, test_a_copy_the_open_segment_feeds_a_block_from_goes_up_right_after_its_first_copy(), test_a_front_step_waiting_on_research_asks_for_that_research(), test_each_bus_line_runs_only_as_far_as_the_standing_blocks_that_use_it(), test_era_one_goes_gears_red_labs_circuits_green(), test_every_block_comes_after_what_it_draws_on() (+9 more)

### Community 111 - "next_step"
Cohesion: 0.16
Nodes (7): ResearchStation, planned_labs_slot(), test_an_overridden_labs_build_goes_free_form_past_a_blocked_slot(), test_no_labs_outside_the_floorplan_while_its_labs_slot_is_planned_but_not_built(), _zones_on(), test_research_station_ports_keep_a_straight_lane_out(), test_once_the_slot_labs_stand_nobody_asks_for_stations_and_the_refusal_names_the_idle_science()

### Community 112 - "cells.py"
Cohesion: 0.14
Nodes (11): _box(), Cell, Ent, mining_area(), rot_dir(), rot_point(), rot_tile(), mine_candidates() (+3 more)

### Community 113 - "level1-iron.yaml"
Cohesion: 0.08
Nodes (23): backends, budgets, actions, idle_tail_ticks, idle_timeout_seconds, observes, ticks, wall_clock_seconds (+15 more)

### Community 114 - "test_chiplets.py"
Cohesion: 0.14
Nodes (14): DummyRun, PocketRun, test_a_building_that_would_wall_the_character_in_is_seen_first(), test_burner_mine_spots_face_any_way_on_a_ragged_patch(), test_never_walks_onto_a_buildings_tile(), test_out_of_reach_says_the_walk_failed(), test_power_station_refuses_without_water(), test_power_station_rotates_to_fit_a_narrow_strip() (+6 more)

### Community 116 - "test_power_wiring.py"
Cohesion: 0.14
Nodes (10): GridCrew, test_a_station_not_yet_wired_in_is_no_anchor_for_other_sites(), test_an_unplugged_engine_means_the_station_is_not_feeding_the_grid(), test_capacity_counts_only_engines_that_feed_the_grid(), test_connect_fails_loudly_when_the_station_stays_an_island(), test_connect_wires_a_new_station_to_the_grid_instead_of_calling_it_powered(), test_layout_for_two_engines_places_both_poles_on_free_ground(), test_station_on_its_own_network_is_not_on_the_grid() (+2 more)

### Community 117 - "_design_segment"
Cohesion: 0.08
Nodes (8): kind(), _design_segment(), _Designer, extra_conflicts(), growth_specs(), _head_terminals(), keep_all(), Segment

### Community 118 - "telemetry.py"
Cohesion: 0.10
Nodes (15): design_feed(), design_slot(), _fab_ents(), _relative(), _slot_ents(), _slot_state(), zones_key(), zones_plan() (+7 more)

### Community 119 - "6. Plan"
Cohesion: 0.07
Nodes (21): rework_old(), 1. What happened, 2. Where the game time went (646 of 690 min inside goals), 3. Why it didn't follow the floorplan, 4. Why it should follow the floorplan, 5. What still stops it (not fixed yet), 6. Plan, Already done today (for reference) (+13 more)

### Community 120 - "ArenaClient"
Cohesion: 0.10
Nodes (5): ArenaClient, ArenaError, test_level2_bootstrap_is_playable(), test_report_ranks_eval_runs(), test_scripted_bot_scores_and_replays()

### Community 121 - "test_modular_factory.py"
Cohesion: 0.18
Nodes (17): _kn(), _open_world(), _plate_fed_design(), SupplyCrew, test_a_background_design_whose_ground_got_built_on_is_not_used(), test_a_goal_names_any_inputs_and_plates_come_in_by_default(), test_a_mine_plate_chest_feeds_one_port_and_a_factory_chest_two(), test_a_paused_factory_goal_keeps_its_design_while_the_ground_is_free() (+9 more)

### Community 122 - "test_run_fixes.py"
Cohesion: 0.11
Nodes (8): test_big_extracts_and_inserts_go_in_calls_the_api_accepts(), Kn, LineWorld, OilRun, test_a_tile_the_game_refuses_is_remembered_so_the_next_layout_avoids_it(), test_an_extract_of_nothing_is_never_sent(), test_no_stand_spot_is_a_clear_failure_not_a_pipe_under_the_character(), test_the_character_never_stands_on_the_pipe_it_lays()

### Community 123 - "slot_build"
Cohesion: 0.13
Nodes (5): build_labs_slot(), labs_slot_design(), slot_blockers(), SlotBuild, _step_along()

### Community 124 - "Module"
Cohesion: 0.10
Nodes (5): BurnerMine, Labs, Module, NoRoom, test_lab_row_gets_a_feeder_chest_and_inserter_at_its_head()

### Community 125 - "roadmap"
Cohesion: 0.08
Nodes (20): automated(), automated_milestone(), burner_to_replace(), crude_demand(), electric_smelting_step(), hand_rate(), _labs_busy(), milestone_rate() (+12 more)

### Community 126 - "level2-bootstrap-timed.yaml"
Cohesion: 0.10
Nodes (20): backends, budgets, action_ticks, actions, idle_tail_ticks, idle_timeout_seconds, observes, ticks (+12 more)

### Community 127 - "stream/watchdog.py"
Cohesion: 0.11
Nodes (25): alert_path(), churn(), clip(), findings(), flags(), goal_kind(), in_window(), load_alerts() (+17 more)

### Community 128 - "test_seed_vetting.py"
Cohesion: 0.09
Nodes (12): lua_command(), _patch(), summarize(), test_opening_book_order(), _survey(), test_a_good_map_passes(), test_a_report_without_survey_is_rejected_and_old_checks_still_apply(), test_hard_maps_are_rejected() (+4 more)

### Community 129 - "SlotBlocked"
Cohesion: 0.20
Nodes (11): SlotBlocked, test_a_blocked_slot_is_cleared_of_leftovers_and_built_again(), one(), test_nothing_clearable_the_error_goes_to_the_deciders(), one(), _crew(), build_one(), test_a_blocked_slot_for_gears_builds_free_form_rather_than_nothing() (+3 more)

### Community 130 - "slots.py"
Cohesion: 0.16
Nodes (10): _search_slots(), dilate(), blocked_by(), _build(), feed_orient(), Lattice, lattice(), Slot (+2 more)

### Community 131 - "level2-bootstrap.yaml"
Cohesion: 0.10
Nodes (19): backends, budgets, actions, idle_tail_ticks, idle_timeout_seconds, observes, ticks, wall_clock_seconds (+11 more)

### Community 132 - "openai_bot.py"
Cohesion: 0.15
Nodes (15): make_claude_client(), dumps(), Call, calls_from_text(), cost_usd(), _for_window(), main(), make_client() (+7 more)

### Community 133 - ".free"
Cohesion: 0.10
Nodes (10): 1. Zones and era segments, 2. Saved factories (design memory), 4. Two lanes, and design ahead, 5. Electric smelting, power, oil, 6. Order of work, and how each step is proven, 7. Status: the blue era (segment 2), 2026-11-27, Hybrid plan: the brain's game, Atlas's space, What run 20261125-214645 showed (+2 more)

### Community 134 - "build"
Cohesion: 0.23
Nodes (9): build(), lay(), lay_one(), run_ok(), ug(), _centre(), _retry(), _runs() (+1 more)

### Community 135 - "Why the bot stalls at blue science (analysis, 2026-11-30)"
Cohesion: 0.11
Nodes (18): 1. Oil and fluids: no sulfur in any of the stalled runs, 2. Logistics: products are made but don't reach consumers, 3. The era-2 changeover is destructive and all-or-nothing (zone runs), 4. Huge builds that can't be capped or interrupted, 5. Health is judged by wiring, not by output, 6. The deciders churn, Bottlenecks, ranked, Changes, by size (+10 more)

### Community 136 - "test_belt_mains.py"
Cohesion: 0.15
Nodes (13): _coal_field(), _iron_scene(), test_a_belt_passing_near_is_tapped_rather_than_a_new_belt_laid_from_a_chest(), test_a_boost_still_prefers_new_supply_from_a_spare_chest(), test_a_chest_right_beside_the_port_still_gets_its_own_short_belt(), test_a_merge_relink_replaces_the_own_belt_by_a_branch_off_the_main(), test_a_second_boiler_branches_off_the_coal_main_and_the_spare_chest_feeds_it_from_the_side(), test_a_splitter_is_preferred_over_an_inserter_tap_once_unlocked() (+5 more)

### Community 137 - "test_controller.py"
Cohesion: 0.24
Nodes (18): ActRequest, ExplodingBackend, req(), session(), test_action_budget_and_rejections_are_charged(), test_action_budget_level_unchanged_by_the_option(), test_advance_costs_only_ticks_and_is_clamped(), test_auto_end_when_all_budgets_spent() (+10 more)

### Community 138 - "Factory"
Cohesion: 0.15
Nodes (3): Factory, Phase 3: placement by supply: the bus and districts, test_a_saved_design_is_not_moved_onto_the_floorplans_reserved_ground()

### Community 140 - "llm_place.py"
Cohesion: 0.09
Nodes (14): refuse(), _cell_label(), describe_nets(), _entries(), explain_failures(), who(), _json(), Layout (+6 more)

### Community 141 - "start_inventory"
Cohesion: 0.11
Nodes (18): start_inventory, assembling-machine-1, boiler, burner-inserter, burner-mining-drill, coal, electric-mining-drill, inserter (+10 more)

### Community 142 - "_run"
Cohesion: 0.12
Nodes (10): ClientKeeper, factorio_exe(), factorio_running(), _hard_map(), kill_tree(), _ore(), port_open(), _run() (+2 more)

### Community 143 - "test_gateway.py"
Cohesion: 0.27
Nodes (14): auth(), start_active(), act(), test_auth_required(), test_body_size_limit(), test_full_run_over_http(), test_internal_errors_hide_details(), test_one_active_run_per_team() (+6 more)

### Community 144 - "test_cell_purity.py"
Cohesion: 0.19
Nodes (10): Base, belt(), Crew, site22(), site22_entities(), test_cell_check_alerts_and_purge_cuts_the_iron_turn(), test_gap_audit_never_bridges_into_an_output_line_tail(), test_jam_found_with_iron_as_the_intruder() (+2 more)

### Community 145 - "test_courier_mid_build.py"
Cohesion: 0.16
Nodes (8): _crew(), _lean(), StubKn, StubWorld, test_a_lean_patrol_leaves_far_cells_and_full_cells_alone(), test_a_lean_patrol_runs_a_short_courier_round_when_a_near_cell_is_dry(), test_stalled_research_takes_packs_from_output_chests_mid_build_even_with_an_old_lab_look(), test_the_courier_books_what_it_left_and_a_cell_runs_dry_by_that_book()

### Community 147 - "Ledger"
Cohesion: 0.18
Nodes (5): compress_observe(), _fmt_counts(), _key(), Ledger, _rle_rows()

### Community 148 - "obs_setup.py"
Cohesion: 0.12
Nodes (10): main(), plan_pairs(), play(), tiles_of(), browser(), Builder, configure(), connect() (+2 more)

### Community 149 - "test_workshop_mine_and_silo"
Cohesion: 0.14
Nodes (6): RealtimeRun, _belts_at(), test_merges_guard_and_foreign_items(), test_capture_map_snapshot(), test_workshop_mine_and_silo(), _wait()

### Community 150 - "test_design_memory.py"
Cohesion: 0.25
Nodes (11): _built(), fac(), gear_design(), _ladder(), test_a_built_factory_is_saved_relative_to_its_anchor(), test_a_rate_within_the_bucket_reuses_and_says_so_a_far_one_designs(), test_a_taken_tile_refuses_the_saved_design(), test_different_inputs_or_a_failed_route_probe_design_fresh() (+3 more)

### Community 151 - "test_mall.py"
Cohesion: 0.14
Nodes (13): test_a_built_blocks_design_is_kept_and_a_replan_holds_exactly_it(), test_two_trees_on_one_tile_are_both_kept_and_both_cleared(), _crew(), _hand_crew(), _kn(), test_construction_items_come_out_of_mall_chests_before_any_crafting(), test_freeworld_craft_reports_every_hand_craft(), test_no_backstop_below_the_threshold_for_non_construction_items_or_with_a_mall_standing() (+5 more)

### Community 152 - "test_trapped.py"
Cohesion: 0.20
Nodes (8): _kn(), test_a_trapped_character_digs_a_door_and_keeps_it_open(), test_far_walks_refused_again_and_again_mean_trapped_whatever_a_probe_says(), test_the_dig_plan_opens_the_pocket_through_one_building(), test_the_fixer_is_asked_when_digging_out_fails_or_the_trap_keeps_coming_back(), test_the_fixer_sees_a_map_and_can_order_a_dig_out(), TrapRun, _world()

### Community 153 - "start_inventory"
Cohesion: 0.12
Nodes (16): start_inventory, assembling-machine-1, boiler, burner-inserter, burner-mining-drill, coal, electric-mining-drill, inserter (+8 more)

### Community 154 - "sandbox-workshop.yaml"
Cohesion: 0.12
Nodes (15): assembler_recipes, backends, clear_obstacles, clock, clock_speed, entities, id, insert_items (+7 more)

### Community 155 - "suites"
Cohesion: 0.12
Nodes (16): checkpoint, scenario, scenario, seed, checkpoint, scenario, seed, budget_min (+8 more)

### Community 156 - "points"
Cohesion: 0.12
Nodes (16): points, blue-auto, blue-tech, green-auto, oil, plastic-auto, plastics, purple-auto (+8 more)

### Community 157 - "test_sim.py"
Cohesion: 0.31
Nodes (13): act(), build_pair(), fresh(), iron_drill_site(), test_drill_furnace_rate_matches_factorio(), test_drop_position_by_direction(), test_fuel_runs_out(), test_furnace_output_caps_at_100() (+5 more)

### Community 158 - "load_env"
Cohesion: 0.18
Nodes (5): main(), LLMStrategist, _load(), load_env(), test_llm_strategist_times_its_call_and_falls_back()

### Community 159 - "add_pumps"
Cohesion: 0.23
Nodes (9): add_pumps(), route_length(), _segments(), test_a_laid_line_is_found_among_a_floor_s_nets_from_its_floor_end(), test_a_long_line_gets_a_pump_every_200_tiles_and_no_segment_reaches_the_limit(), test_a_long_line_waits_for_pumps_until_engine_units_can_be_had(), test_short_lines_are_left_alone_and_a_blocked_spot_moves_the_pump_on(), test_two_plain_pipes_in_a_straight_run_become_a_pump() (+1 more)

### Community 160 - "rates"
Cohesion: 0.53
Nodes (15): rates, rates, rates, rates, rates, rates, blue, green (+7 more)

### Community 161 - "rate"
Cohesion: 0.16
Nodes (15): pass, about, budget_min, pass, start, pass, pass, milestone (+7 more)

### Community 162 - "test_fab_plan.py"
Cohesion: 0.19
Nodes (10): _fac(), test_a_big_factory_is_split_after_its_quick_try_and_the_split_is_remembered(), build(), test_a_factory_that_cannot_reach_an_input_anywhere_is_not_split(), test_a_far_input_is_a_trunk_job_and_never_rules_a_place_out(), test_a_quick_try_is_two_places_at_the_full_rate(), test_a_quick_try_skips_the_own_mines_fallback(), test_after_one_split_the_next_try_is_quick_too() (+2 more)

### Community 163 - "types"
Cohesion: 0.16
Nodes (6): test_hand_mining_makes_room_once_and_tries_again(), test_the_builds_own_raw_materials_over_four_stacks_go_to_storage_when_nothing_else_can(), _crew(), test_research_that_does_not_move_fails_the_wait_in_minutes_and_names_the_packs(), test_research_that_moves_but_is_far_off_lets_the_crew_go(), test_research_that_moves_is_waited_for_until_it_is_done()

### Community 164 - "test_upgrade28.py"
Cohesion: 0.14
Nodes (10): test_a_boost_books_only_what_its_chain_lacks(), test_a_coal_feed_hand_mines_only_a_bridge(), test_a_feed_that_puts_nothing_in_fails(), test_a_port_goes_to_a_source_that_covers_it_before_a_nearer_short_one(), test_an_upsize_replace_is_never_dropped_as_a_move(), test_relink_of_a_station_lays_its_pack_belts_again(), test_stalled_research_tops_up_a_handful_of_packs(), test_the_coal_round_stops_once_it_has_enough_and_takes_belt_sources_last() (+2 more)

### Community 165 - "controller.py"
Cohesion: 0.07
Nodes (10): SlotPool, _file_hash(), _fingerprint(), make(), _trim_for_log(), _make_backend(), _crew_graph(), SavingBackend (+2 more)

### Community 167 - "Plan: past blue science, measurably (2026-12-01)"
Cohesion: 0.14
Nodes (13): Agents and parallel work, How we work from now on (see CLAUDE.md), Is the slower start fine because of the floorplan?, North star and targets, Phase 0: measuring (done today, plus the baseline), Phase 1: stop the bot breaking itself (floorplan stability), Phase 2: the blue chain as one block, Phase 3: whole game, and the floorplan question settled by data (+5 more)

### Community 168 - "test_bus_audit.py"
Cohesion: 0.15
Nodes (7): _step(), test_a_bus_repair_drops_the_holes_whose_piece_already_stands(), test_a_long_line_is_looked_at_in_windows_inside_the_observe_radius(), test_a_planned_piece_already_on_the_ground_counts_as_placed_not_as_a_gap(), test_a_starving_slot_factory_gets_its_missing_bus_pieces_queued(), test_an_unfed_port_is_left_to_the_link_step(), test_the_whole_bus_check_finds_a_missing_piece_far_down_a_laid_line()

### Community 169 - "test_bus_iron_join.py"
Cohesion: 0.20
Nodes (8): _Base, _join_crew(), _site(), test_a_belt_fed_by_an_underground_exit_or_a_turn_can_be_joined_from_the_side(), test_a_move_that_would_rebuild_an_item_the_bus_already_makes_is_dropped_even_forced(), test_a_turn_itself_is_never_a_join_point(), test_no_more_mines_when_spare_sources_wait_for_a_join_point(), test_the_oil_scan_looks_at_the_new_field_not_the_two_known_wells()

### Community 170 - "test_remove_stash.py"
Cohesion: 0.21
Nodes (6): _crew(), _old_factory(), StubKn, StubWorld, test_a_clear_first_rebuild_keeps_the_parts_and_a_handful_stays_when_there_is_room(), test_a_removal_leaves_its_buildings_in_storage_but_what_the_goal_in_hand_needs()

### Community 171 - "pytest"
Cohesion: 0.10
Nodes (20): _fix_empty(), _lua_string(), Task, test_underground_needs_a_belt_type(), test_automation_level_rules_on_real_factorio(), _req(), _session(), _task() (+12 more)

### Community 172 - "situation"
Cohesion: 0.11
Nodes (16): _agenda(), _diagnoses(), _frontier(), _plan_waited(), situation(), is_frontier(), may_interrupt(), next_goal() (+8 more)

### Community 173 - "automation-realtime.yaml"
Cohesion: 0.15
Nodes (12): assembler_recipes, backends, clear_obstacles, clock, entities, id, insert_items, practice_seeds (+4 more)

### Community 174 - "test_chop_stale_trees.py"
Cohesion: 0.23
Nodes (5): _Acts, _Obstacles, test_a_building_taken_by_a_tree_pickup_goes_straight_back(), test_a_tree_remembered_under_one_of_our_buildings_is_skipped(), _world()

### Community 177 - "automation.yaml"
Cohesion: 0.17
Nodes (11): assembler_recipes, backends, clear_obstacles, entities, id, insert_items, practice_seeds, recipes (+3 more)

### Community 178 - "Why we didn't advance: the root causes"
Cohesion: 0.13
Nodes (13): _take_wrong(), 1. One fragile bus carries all science, and the bot breaks its own bus, 2. The deciders diagnose correctly but have no lever that works, 3. The base around the bus head is congested, 4. Rules and overseer fight instead of cooperating, 5. Research was left idle, 6. My self-upgrades: one good, one harmful, Result in one paragraph (+5 more)

### Community 179 - "config.yaml"
Cohesion: 0.17
Nodes (11): about, budget_min, start, budget, eval_daily_usd, parallel, stall_real_min, stop_grace_real_min (+3 more)

### Community 180 - "test_self_upgrade_5.py"
Cohesion: 0.16
Nodes (13): _burner(), _electric(), _gate_crew(), _queue_crew(), _red(), ReplaceCrew, test_a_failed_replacement_comes_down_again_and_its_feeders_stay(), test_a_goal_the_new_plan_covers_is_not_doubled_and_forbidden_ones_go() (+5 more)

### Community 181 - "test_patch_use.py"
Cohesion: 0.24
Nodes (5): _crew(), test_no_room_for_a_row_builds_a_dense_field_on_what_the_rows_left(), build(), test_raw_ore_into_chests_and_other_errors_get_no_field(), test_when_the_field_fails_for_another_reason_the_patch_stays_full_as_the_row_said()

### Community 182 - "test_refinery_ports.py"
Cohesion: 0.21
Nodes (4): _kn(), test_a_refinery_piped_on_the_old_connections_is_piped_again(), test_a_starved_factory_gets_its_chest_input_carried_in_when_a_kit_needs_its_product(), test_basic_oil_processing_uses_the_refinerys_crude_input_and_petroleum_output()

### Community 183 - "test_supply.py"
Cohesion: 0.27
Nodes (9): _crew(), kn(), test_a_full_patch_swaps_burners_for_electric_drills_then_goes_farther_out(), test_a_module_the_overseer_forbids_is_skipped_for_the_next_option(), test_any_plate_ore_or_steel_gap_gets_a_build_sized_to_it(), test_before_electric_drills_the_same_gap_gets_burner_drills(), test_no_field_before_its_column_can_lift_coal_and_early_rows_are_swapped_later(), test_red_science_is_automated_only_once_the_games_milestone_says_so() (+1 more)

### Community 184 - "test_zones_wells.py"
Cohesion: 0.30
Nodes (8): _cell_hits(), fresh_zones(), test_a_floorplan_drawn_with_wells_known_keeps_off_them(), test_an_unused_slot_on_a_well_is_dropped_a_used_one_carved(), test_the_build_hook_keeps_wells_clear_once_per_change_and_retries_the_oil_corridor(), test_the_spine_grows_round_known_wells_and_the_oil_corridor_reaches_them(), test_wells_beside_an_open_segments_slot_are_carved_out_not_cut(), test_wells_past_the_used_part_cut_the_spine_short()

### Community 185 - "Logistics that scale: lines, a bus, and inputs as nodes"
Cohesion: 0.11
Nodes (8): Built 2026-11-24 (second patch): no bans on short supply, real outposts, oil always found, Built 2026-11-24 (third patch, mid-run in 20261124-120854): labs fed, copper read right, no long waits, Decisions taken (change here if wrong), Logistics that scale: lines, a bus, and inputs as nodes, Order and size, Verifying, What was built (phases 0–2), Why (what the run showed)

### Community 187 - "test_belt_integrity.py"
Cohesion: 0.19
Nodes (12): _broken_link_crew(), _dry_coal_mine(), test_a_column_that_stands_although_its_build_failed_is_claimed_not_built_again(), build(), test_a_dry_coal_mine_feeding_a_belt_is_rebuilt_on_fresh_ore_at_once(), test_a_dry_mine_is_only_removed_when_its_patch_has_no_room_left(), test_a_link_that_stands_as_planned_is_left_alone(), test_a_link_whose_underground_was_turned_round_is_taken_up_and_laid_again() (+4 more)

### Community 188 - "test_bottleneck.py"
Cohesion: 0.25
Nodes (6): _blue_crew(), _crew(), test_no_frontier_once_every_unlocked_pack_is_made_at_its_rate(), test_nothing_short_no_root_cause(), test_the_chain_goes_down_to_the_deepest_short_input(), test_the_science_frontier_lists_the_next_packs_stages_raw_first_and_names_the_first_short_one()

### Community 189 - "test_claude_adapter.py"
Cohesion: 0.20
Nodes (8): _client(), stream(), _resp(), _Stream, test_a_json_decision_round_trip(), test_every_call_is_logged_with_its_tokens(), test_tools_and_history_and_refusal(), _usage_log()

### Community 190 - "test_floors.py"
Cohesion: 0.36
Nodes (4): _plastic_site(), test_a_cell_that_has_stood_still_for_20_minutes_counts_for_nothing(), test_removing_a_workshop_frees_its_slots_pipes_and_pumpjacks(), test_the_patrol_keeps_track_of_which_cells_work()

### Community 191 - "points"
Cohesion: 0.20
Nodes (10): automation-science-pack, copper-cable, copper-plate, electronic-circuit, inserter, iron-gear-wheel, iron-plate, logistic-science-pack (+2 more)

### Community 192 - "points"
Cohesion: 0.20
Nodes (10): automation-science-pack, copper-cable, copper-plate, electronic-circuit, inserter, iron-gear-wheel, iron-plate, logistic-science-pack (+2 more)

### Community 193 - "score"
Cohesion: 0.20
Nodes (10): score, balance, item, tiers, type, window_at_build_end, chain, item (+2 more)

### Community 194 - "score"
Cohesion: 0.20
Nodes (10): score, balance, item, tiers, type, window_at_build_end, chain, item (+2 more)

### Community 195 - "green-d1de4b"
Cohesion: 0.20
Nodes (9): green-d1de4b, added, era, minute, note, run, save, seed (+1 more)

### Community 196 - "test_frontier_aging.py"
Cohesion: 0.27
Nodes (8): _queues(), test_a_build_still_placing_runs_past_its_budget_up_to_a_hard_cap(), test_an_empty_plan_or_waits_only_never_age(), test_fixes_go_first_until_the_plan_has_waited_too_long(), test_only_quick_fuel_fixes_still_go_before_an_aged_goal_and_waits_are_skipped(), test_research_goals_pass_through_without_ending_the_wait(), test_the_overseer_cannot_pause_or_drop_an_aged_goal_but_its_orders_queue_behind_it(), test_the_overseers_orders_hold_the_plan_back_longer_than_other_fixes()

### Community 197 - "test_zones_twins.py"
Cohesion: 0.38
Nodes (7): removals(), _setup(), test_a_science_twin_waits_for_the_slots_labs(), test_a_slot_factory_that_does_not_run_retires_nothing(), test_a_twin_something_still_takes_from_stays(), test_segment_one_asks_for_the_research_it_waits_on_and_no_longer_waits_for_green(), test_the_start_yard_twin_goes_once_the_slot_factory_has_run_a_while()

### Community 200 - "green-148b5e"
Cohesion: 0.22
Nodes (9): green-148b5e, added, era, minute, note, run, save, seed (+1 more)

### Community 201 - "green-3682a2"
Cohesion: 0.22
Nodes (9): green-3682a2, added, era, minute, note, run, save, seed (+1 more)

### Community 202 - "plastics-148b5e"
Cohesion: 0.22
Nodes (9): plastics-148b5e, added, era, minute, note, run, save, seed (+1 more)

### Community 203 - "plastics-3682a2"
Cohesion: 0.22
Nodes (9): plastics-3682a2, added, era, minute, note, run, save, seed (+1 more)

### Community 204 - "plastics-d1de4b"
Cohesion: 0.22
Nodes (9): plastics-d1de4b, added, era, minute, note, run, save, seed (+1 more)

### Community 205 - "red-3682a2"
Cohesion: 0.22
Nodes (9): red-3682a2, added, era, minute, note, run, save, seed (+1 more)

### Community 206 - "red-d1de4b"
Cohesion: 0.22
Nodes (9): red-d1de4b, added, era, minute, note, run, save, seed (+1 more)

### Community 207 - "test_factorio.py"
Cohesion: 0.20
Nodes (7): replay_run(), test_automation_bot_reaches_tier1_and_replay_is_identical(), test_crew_bot_builds_tier1_in_real_time_and_replay_is_identical(), test_realtime_clock_walking_rate_limit_and_replay(), test_scripted_bot_on_real_factorio_and_replay_is_identical(), test_time_only_level_on_real_factorio_and_replay(), test_world_stays_paused_and_ticks_are_exact()

### Community 209 - "budgets"
Cohesion: 0.25
Nodes (8): budgets, actions, idle_tail_ticks, idle_timeout_seconds, min_action_gap_ticks, observes, ticks, wall_clock_seconds

### Community 210 - "budgets"
Cohesion: 0.25
Nodes (8): budgets, actions, idle_tail_ticks, idle_timeout_seconds, min_action_gap_ticks, observes, ticks, wall_clock_seconds

### Community 212 - "FakeWorld"
Cohesion: 0.09
Nodes (4): FakeGame, FakeWorld, test_a_slot_build_places_every_building_and_keeps_the_rest_as_gaps(), place()

### Community 214 - "route_poles"
Cohesion: 0.18
Nodes (6): route_poles(), _big(), test_a_belt_tier_is_picked_by_flow_and_every_check_knows_all_tiers(), test_a_long_line_goes_over_big_poles_in_straight_steps(), test_no_big_poles_without_the_research_or_steel(), test_a_long_line_uses_medium_poles_but_meets_small_ones_within_their_reach()

### Community 215 - "test_workshop_room.py"
Cohesion: 0.38
Nodes (3): test_a_new_floor_keeps_its_growth_room_and_grows_into_it(), test_another_floor_cannot_take_a_kept_room(), _world()

### Community 216 - "FactorioAI freeplay: how to work on this repo"
Cohesion: 0.29
Nodes (6): FactorioAI freeplay: how to work on this repo, Prefer less code, Standing constraints, The live stream is not the test bench, The one rule: measure every change, Where things are

### Community 217 - "budgets"
Cohesion: 0.29
Nodes (7): budgets, actions, idle_tail_ticks, idle_timeout_seconds, observes, ticks, wall_clock_seconds

### Community 218 - "limits"
Cohesion: 0.29
Nodes (7): limits, batch_max_ops, batch_op_gap_ticks, chart_radius, observe_radius, observe_range, scan_radius

### Community 219 - "milestones"
Cohesion: 0.29
Nodes (7): id, name, points, working, score, milestones, type

### Community 220 - "max_teardowns"
Cohesion: 0.48
Nodes (7): guards, guards, guards, guards, max_dead_min, max_teardowns, guards

### Community 221 - "Evals: measured progress for the brain bot"
Cohesion: 0.29
Nodes (6): Checkpoints, Commands (run from freeplay/), Evals: measured progress for the brain bot, Noise, The ladder, Where things are

### Community 222 - "power_room"
Cohesion: 0.22
Nodes (7): _power_room(), coal_short(), grow_power(), grow_power_instead(), _limit_why(), power_room(), _sp()

### Community 223 - "Eval scoreboard"
Cohesion: 0.33
Nodes (5): Eval scoreboard, Last 25 evals, Profile: full, Profile: rules, Profile: stream

### Community 224 - "OilWorld"
Cohesion: 0.14
Nodes (4): OilWorld, PoweredBase, test_pumpjack_needs_power(), test_pumpjack_takes_the_next_well_when_one_is_covered()

### Community 226 - "full"
Cohesion: 0.40
Nodes (5): about, budget_min, guards, start, full

### Community 227 - "profiles"
Cohesion: 0.40
Nodes (5): flags, profiles, full, rules, flags

### Community 228 - "red-to-green"
Cohesion: 0.40
Nodes (5): about, budget_min, pass, start, red-to-green

### Community 230 - "green-to-plastic"
Cohesion: 0.50
Nodes (4): about, budget_min, start, green-to-plastic

### Community 232 - "Preempted"
Cohesion: 0.17
Nodes (8): Preempted, 2026-12-05 — Analyse du dépôt, Architecture et charge visée, Ensuite, Passation — FactorioAI, À corriger en priorité, test_a_pause_asked_for_one_goal_never_stops_the_next(), test_its_interrupt_stops_an_urgent_goal_at_the_next_moment_nothing_is_half_placed()

### Community 242 - "typing"
Cohesion: 0.22
Nodes (3): ClaudeAdapter, _log_usage(), _text()

### Community 243 - "FeedCrew"
Cohesion: 0.29
Nodes (7): FeedCrew, _kn(), test_a_factory_with_gear_and_circuit_ports_gets_their_factories_first(), test_a_feeder_that_cannot_be_built_stops_the_build_and_names_the_input(), test_a_split_chain_without_asked_inputs_gets_feeders_for_what_the_split_took_out(), test_feeders_stop_at_the_depth_cap_and_other_modules_get_none(), test_spare_supply_is_subtracted_and_enough_spare_builds_nothing()

### Community 244 - "modfit.py"
Cohesion: 0.27
Nodes (5): alerts(), _can_have(), _machines(), module_item(), targets()

### Community 246 - "TileWorld"
Cohesion: 0.24
Nodes (6): _base(), _powered(), test_a_burner_row_is_unchanged_before_electric_furnaces(), test_an_electric_row_has_no_coal_belt_no_burners_and_every_unit_on_a_pole(), test_an_electric_steel_column_keeps_its_chests_and_its_iron_link(), TileWorld

### Community 249 - "_layout"
Cohesion: 0.29
Nodes (4): _copy_ledger(), _layout(), place_oil_stub(), _undo_oil()

### Community 250 - "FuelCrew"
Cohesion: 0.33
Nodes (4): FuelCrew, _row(), test_a_coal_belt_linked_moments_ago_is_given_time_to_fill(), test_smelters_out_of_fuel_raise_the_alert_that_fixes_the_cause()

### Community 251 - "test_power_feed.py"
Cohesion: 0.48
Nodes (5): _station(), test_a_station_no_belt_port_fits_is_replaced_by_a_belt_fed_one(), test_a_station_with_hand_fed_boilers_grows_belt_fed_ones_by_itself(), test_before_coal_belts_hand_feeding_is_the_way(), test_once_belt_fed_boilers_outnumber_the_hand_fed_ones_nothing_more_is_asked()

### Community 254 - "test_feeds.py"
Cohesion: 0.40
Nodes (4): _grid(), test_a_fed_plate_is_one_feed_not_one_cell_per_furnace(), test_green_science_designs_with_two_feeds_on_one_side_where_chests_found_no_room(), test_the_feed_side_points_at_the_nearest_line_of_its_plate()

### Community 255 - "test_mine_upgrades.py"
Cohesion: 0.53
Nodes (4): _crew(), test_a_small_row_on_plenty_of_ore_gets_an_upgrade_with_its_order(), test_burner_pairs_come_first_among_the_mines_a_field_replaces(), test_no_upgrade_on_thin_ground_or_before_fields_are_possible()

## Knowledge Gaps
- **1 isolated node(s):** `factorio-arena`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 2877 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **43 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Crew` connect `Crew` to `Crew`, `crew.py`, `SlotBlocked`, `_crew`, `.link`, `assess.py`, `test_a_link_pole_another_site_is_wired_over_stays_standing_and_becomes_its_pole`, `test_belt_mains.py`, `overseer.py`, `Site`, `nodes.py`, `.cells`, `_crew`, `test_courier_mid_build.py`, `FreeWorld`, `play`, `._connect`, `test_workshop_mine_and_silo`, `fresh_zones`, `test_goal_caps_and_saves.py`, `.run_goal`, `Foreman`, `test_mall.py`, `arena/cli.py`, `test_zones.py`, `._plan_link`, `.research`, `add_pumps`, `_segment1_built`, `SmelterColumn`, `types`, `test_upgrade28.py`, `controller.py`, `test_bus_iron_join.py`, `test_remove_stash.py`, `agenda_of`, `._finish_outpost_once`, `test_head_columns.py`, `test_self_upgrade_5.py`, `test_electric_smelting.py`, `test_patch_use.py`, `test_refinery_ports.py`, `GridWorld`, `Logistics that scale: lines, a bus, and inputs as nodes`, `test_supply.py`, `test_workshop.py`, `get`, `triage.py`, `mall.py`, `test_zones_oil_zone.py`, `test_oil_supply.py`, `_link_crew`, `build_order.py`, `Base`, `workshop.py`, `test_belt_safety.py`, `test_oil_scout.py`, `._minute`, `test_era_research.py`, `test_a_pumpjack_build_with_too_few_wells_looks_for_another_field_first`, `test_a_workshop_whose_water_is_out_of_reach_fails_before_power_is_built`, `Preempted`, `YardWorld`, `test_kit_gather.py`, `next_step`, `FeedCrew`, `modfit.py`, `StorageWorld`, `test_power_wiring.py`, `ArenaClient`, `test_modular_factory.py`?**
  _High betweenness centrality (0.146) - this node is a cross-community bridge._
- **Are the 109 inferred relationships involving `Crew` (e.g. with `report()` and `Base`) actually correct?**
  _`Crew` has 109 INFERRED edges - model-reasoned connections that need verification._
- **What connects `factorio-arena` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Crew` be split into smaller, more focused modules?**
  _Cohesion score 0.037658227848101265 - nodes in this community are weakly interconnected._
- **Why does `Site` connect `Site` to `Crew`, `crew.py`, `_crew`, `.link`, `assess.py`, `zones.py`, `modules.py`, `nodes.py`, `.cells`, `_crew`, `FreeWorld`, `._connect`, `fresh_zones`, `test_goal_caps_and_saves.py`, `.run_goal`, `Foreman`, `SteamPower`, `test_zones.py`, `._plan_link`, `_segment1_built`, `SmelterColumn`, `lay_bus`, `Workshop`, `agenda_of`, `math`, `test_head_columns.py`, `test_electric_smelting.py`, `test_overseer.py`, `GridWorld`, `test_workshop.py`, `ElectricMine`, `get`, `test_lifecycle.py`, `world.py`, `outposts.py`, `test_zones_oil_zone.py`, `Crew`, `Outpost`, `test_oil_supply.py`, `_link_crew`, `test_gaps.py`, `Base`, `workshop.py`, `belts.py`, `test_progress_first.py`, `test_oil_scout.py`, `._minute`, `test_era_research.py`, `YardWorld`, `The brain bot`, `test_build_order.py`, `next_step`, `test_chiplets.py`, `test_power_wiring.py`, `test_modular_factory.py`, `slot_build`, `Module`, `roadmap`, `SlotBlocked`, `test_belt_mains.py`, `test_cell_purity.py`, `test_courier_mid_build.py`, `test_workshop_mine_and_silo`, `test_mall.py`, `test_fab_plan.py`, `test_upgrade28.py`, `controller.py`, `test_bus_audit.py`, `test_remove_stash.py`, `._finish_outpost_once`, `test_self_upgrade_5.py`, `test_refinery_ports.py`, `test_supply.py`, `Logistics that scale: lines, a bus, and inputs as nodes`, `test_belt_integrity.py`, `test_bottleneck.py`, `test_floors.py`, `test_zones_twins.py`, `test_a_pumpjack_build_with_too_few_wells_looks_for_another_field_first`, `TileWorld`, `.build`, `FuelCrew`, `test_power_feed.py`, `test_feeds.py`, `test_mine_upgrades.py`, `test_overseer_override.py`, `test_a_link_pole_another_site_is_wired_over_stays_standing_and_becomes_its_pole`?**
  _High betweenness centrality (0.099) - this node is a cross-community bridge._
- **Are the 258 inferred relationships involving `Site` (e.g. with `Crew` and `_depleted()`) actually correct?**
  _`Site` has 258 INFERRED edges - model-reasoned connections that need verification._
- **Should `crew.py` be split into smaller, more focused modules?**
  _Cohesion score 0.03865546218487395 - nodes in this community are weakly interconnected._
`timescale 1ns / 1ps

module digital_controller_tb;

    reg reset, enable, input_a, input_b;
    reg expected;
    wire out;

    integer input_file, report_file;
    integer status, total, passed, failed;
    reg [127:0] case_id;

    digital_controller dut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .out(out)
    );

    initial begin
        total = 0;
        passed = 0;
        failed = 0;

        $dumpfile("results/waveform.vcd");
        $dumpvars(0, digital_controller_tb);

        input_file = $fopen("results/test_vectors.txt", "r");
        report_file = $fopen("results/simulation_results.csv", "w");

        if (input_file == 0 || report_file == 0)
            $fatal(1, "Unable to open required files");

        $fdisplay(report_file,
            "case_id,reset,enable,input_a,input_b,expected,observed,result");

        $display("DIGITAL CONTROLLER TESTBENCH");

        while (!$feof(input_file)) begin

            status = $fscanf(input_file,
                "%s %b %b %b %b %b",
                case_id, reset, enable,
                input_a, input_b, expected);

            if (status == 6) begin
                #10;
                total = total + 1;

                if (out === expected) begin
                    passed = passed + 1;

                    $display("%0s | Expected=%b Observed=%b | PASS",
                        case_id, expected, out);

                    $fdisplay(report_file,
                        "%0s,%b,%b,%b,%b,%b,%b,PASS",
                        case_id, reset, enable,
                        input_a, input_b, expected, out);

                end else begin
                    failed = failed + 1;

                    $display("%0s | Expected=%b Observed=%b | FAIL",
                        case_id, expected, out);

                    $fdisplay(report_file,
                        "%0s,%b,%b,%b,%b,%b,%b,FAIL",
                        case_id, reset, enable,
                        input_a, input_b, expected, out);
                end

            end else if (status != -1 && (status != 0 || !$feof(input_file))) begin
                $fatal(1, "Malformed test vector");
            end
        end

        $display("----------------------------");
        $display("Total tests : %0d", total);
        $display("Passed      : %0d", passed);
        $display("Failed      : %0d", failed);

        $fclose(input_file);
        $fclose(report_file);

        if (failed != 0 || total != 16)
            $fatal(1, "TESTBENCH FAILED");

        $display("TESTBENCH PASSED");
        $finish;
    end

endmodule


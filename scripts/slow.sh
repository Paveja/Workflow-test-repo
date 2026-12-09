#!/usr/bin/env bash
# Takes 10 seconds. Set the node's timeout to 2-5 seconds to test timeouts (case 29).
echo "slow: start"
sleep 10
echo "slow: done (should not be reached when the timeout is shorter than 10s)"
